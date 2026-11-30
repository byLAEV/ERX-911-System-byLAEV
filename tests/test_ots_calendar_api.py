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
                self_test.assertEqual(32, len(commitment))
                self_test.assertGreater(timeout, 0)
                return Timestamp(commitment)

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
                return Timestamp(commitment)

        result = stamp_manifest_via_calendars(
            self.manifest,
            calendars=("https://available.example", "https://unavailable.example"),
            min_success=1,
            calendar_factory=MixedCalendar,
        )
        self.assertEqual(("https://available.example",), result.successful_calendars)
        self.assertEqual(("https://unavailable.example",), result.failed_calendars)
        self.assertTrue(result.proof_path.is_file())


if __name__ == "__main__":
    unittest.main()
