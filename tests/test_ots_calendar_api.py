import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

try:
    from opentimestamps.core.timestamp import Timestamp
    OTS_AVAILABLE = True
except ImportError:
    OTS_AVAILABLE = False

from erx_utxo.ots_api import (
    OTSCalendarSubmissionError,
    stamp_manifest_via_calendars,
    upgrade_proof_via_calendars,
)


@unittest.skipUnless(OTS_AVAILABLE, "install project optional [ots] dependencies")
class DirectCalendarAPITests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.manifest = Path(self.tmp.name) / "manifest.json"
        self.manifest.write_bytes(b'{"environment":"SYNTHETIC","call_id":"test"}')

    def test_direct_api_merges_calendar_response_and_writes_bound_proof(self):
        from opentimestamps.core.timestamp import Timestamp
        urls = ("https://calendar-a.example", "https://calendar-b.example")

        class FakeCalendar:
            def __init__(self, url, user_agent):
                self.url = url
                self.user_agent = user_agent

            def submit(self, commitment, timeout):
                from opentimestamps.core.notary import PendingAttestation
                self_test.assertEqual(32, len(commitment))
                self_test.assertGreater(timeout, 0)
                response = Timestamp(commitment)
                response.attestations.add(PendingAttestation(self.url))
                return response

        self_test = self
        result = stamp_manifest_via_calendars(
            self.manifest,
            calendars=urls,
            min_success=2,
            calendar_factory=FakeCalendar,
        )
        self.assertEqual(2, len(result.successful_calendars))
        self.assertTrue(result.proof_path.is_file())
        self.assertEqual(64, len(result.manifest_sha256))
        self.assertEqual(
            hashlib.sha256(self.manifest.read_bytes()).hexdigest(),
            result.manifest_sha256,
        )
        from opentimestamps.core.serialize import StreamDeserializationContext
        from opentimestamps.core.timestamp import DetachedTimestampFile
        with result.proof_path.open("rb") as proof_file:
            restored = DetachedTimestampFile.deserialize(
                StreamDeserializationContext(proof_file)
            )
        self.assertEqual(hashlib.sha256(self.manifest.read_bytes()).digest(), restored.file_digest)

    def test_no_calendar_response_means_no_proof(self):
        class BrokenCalendar:
            def __init__(self, url, user_agent):
                pass

            def submit(self, commitment, timeout):
                raise OSError("calendar unavailable")

        proof = Path(self.tmp.name) / "no-proof.ots"
        with self.assertRaises(OTSCalendarSubmissionError):
            stamp_manifest_via_calendars(
                self.manifest,
                calendars=("https://calendar-a.example",),
                proof_path=proof,
                calendar_factory=BrokenCalendar,
            )
        self.assertFalse(proof.exists())

    def test_existing_proof_is_never_overwritten(self):
        proof = Path(str(self.manifest) + ".ots")
        proof.write_bytes(b"preserve")
        with self.assertRaises(FileExistsError):
            stamp_manifest_via_calendars(
                self.manifest,
                calendars=("https://calendar-a.example",),
            )
        self.assertEqual(b"preserve", proof.read_bytes())

    def test_rejects_non_https_calendar(self):
        with self.assertRaises(ValueError):
            stamp_manifest_via_calendars(
                self.manifest,
                calendars=("http://calendar.example",),
            )

    def test_invalid_calendar_response_does_not_create_proof(self):
        class InvalidCalendar:
            def __init__(self, url, user_agent):
                pass

            def submit(self, commitment, timeout):
                return b"not-an-OTS-timestamp"

        proof = Path(self.tmp.name) / "invalid-response.ots"
        with self.assertRaises(OTSCalendarSubmissionError):
            stamp_manifest_via_calendars(
                self.manifest,
                calendars=("https://calendar-a.example",),
                proof_path=proof,
                calendar_factory=InvalidCalendar,
            )
        self.assertFalse(proof.exists())

    def test_one_calendar_failure_does_not_discard_successful_response(self):
        class MixedCalendar:
            def __init__(self, url, user_agent):
                self.url = url

            def submit(self, commitment, timeout):
                if self.url.endswith("unavailable.example"):
                    raise OSError("calendar unavailable")
                from opentimestamps.core.notary import PendingAttestation
                response = Timestamp(commitment)
                response.attestations.add(PendingAttestation(self.url))
                return response

        result = stamp_manifest_via_calendars(
            self.manifest,
            calendars=("https://available.example", "https://unavailable.example"),
            min_success=1,
            calendar_factory=MixedCalendar,
        )
        self.assertEqual(("https://available.example",), result.successful_calendars)
        self.assertEqual(("https://unavailable.example",), result.failed_calendars)
        self.assertTrue(result.proof_path.is_file())

    def test_rejects_calendar_credentials_and_query_parameters(self):
        for url in (
            "https://user:password@calendar.example",
            "https://calendar.example?token=secret",
            "https://calendar.example#fragment",
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                stamp_manifest_via_calendars(self.manifest, calendars=(url,))

    def test_rejects_manifest_over_safety_limit(self):
        from erx_utxo.ots_api import MAX_MANIFEST_BYTES
        self.manifest.write_bytes(b"x" * (MAX_MANIFEST_BYTES + 1))
        with self.assertRaises(ValueError):
            stamp_manifest_via_calendars(
                self.manifest,
                calendars=("https://calendar.example",),
            )

    def test_direct_get_api_upgrades_pending_proof_without_mutating_source(self):
        from opentimestamps.core.notary import (
            BitcoinBlockHeaderAttestation,
            PendingAttestation,
        )

        calendar_uri = "https://calendar-a.example"

        class SubmitCalendar:
            def __init__(self, url, user_agent):
                self.url = url

            def submit(self, commitment, timeout):
                response = Timestamp(commitment)
                response.attestations.add(PendingAttestation(self.url))
                return response

        stamped = stamp_manifest_via_calendars(
            self.manifest,
            calendars=(calendar_uri,),
            calendar_factory=SubmitCalendar,
        )
        original_bytes = stamped.proof_path.read_bytes()

        class UpgradeCalendar:
            def __init__(self, url, user_agent):
                self.url = url

            def get_timestamp(self, commitment, timeout):
                response = Timestamp(commitment)
                response.attestations.add(BitcoinBlockHeaderAttestation(850000))
                return response

        upgraded = upgrade_proof_via_calendars(
            stamped.proof_path,
            allowed_calendars=(calendar_uri,),
            calendar_factory=UpgradeCalendar,
        )
        self.assertEqual(1, upgraded.fetched_responses)
        self.assertEqual(1, upgraded.bitcoin_attestations)
        self.assertIsNotNone(upgraded.upgraded_proof_path)
        self.assertEqual(original_bytes, stamped.proof_path.read_bytes())

        from opentimestamps.core.serialize import StreamDeserializationContext
        from opentimestamps.core.timestamp import DetachedTimestampFile
        with upgraded.upgraded_proof_path.open("rb") as proof_file:
            restored = DetachedTimestampFile.deserialize(
                StreamDeserializationContext(proof_file)
            )
        self.assertTrue(any(
            isinstance(attestation, BitcoinBlockHeaderAttestation)
            for _, attestation in restored.timestamp.all_attestations()
        ))

    def test_direct_get_api_rejects_untrusted_pending_calendar_uri(self):
        from opentimestamps.core.notary import PendingAttestation

        class SubmitCalendar:
            def __init__(self, url, user_agent):
                self.url = url

            def submit(self, commitment, timeout):
                response = Timestamp(commitment)
                response.attestations.add(PendingAttestation(self.url))
                return response

        stamped = stamp_manifest_via_calendars(
            self.manifest,
            calendars=("https://untrusted.example",),
            calendar_factory=SubmitCalendar,
        )

        class MustNotBeCalled:
            def __init__(self, url, user_agent):
                raise AssertionError("untrusted URI must not be contacted")

        result = upgrade_proof_via_calendars(
            stamped.proof_path,
            calendar_factory=MustNotBeCalled,
        )
        self.assertIsNone(result.upgraded_proof_path)
        self.assertEqual(("https://untrusted.example",), result.failed_calendars)
        self.assertEqual(0, result.fetched_responses)


if __name__ == "__main__":
    unittest.main()
