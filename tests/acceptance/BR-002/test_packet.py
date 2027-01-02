"""Independent packet builder and black-box acceptance tests. No external inputs."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


HERE = Path(__file__).resolve().parent
CLI = HERE / "verify.py"
BASE = HERE.parents[2]
REV = "a1" * 20
OLDER = "b2" * 20
MARKER = "synthetic-private-marker"


def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


def index(files):
    h = hashlib.sha256()
    for name in sorted(files):
        h.update(f"{name}\t{hash_bytes(files[name])}\n".encode())
    return h.hexdigest()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def dump(path, value):
    data = (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()
    write(path, data)
    return hash_bytes(data)


def read(path):
    return json.loads(path.read_bytes())


def files_at(path):
    return {p.relative_to(path).as_posix(): p.read_bytes() for p in path.rglob("*") if p.is_file()}


def build(path, revision=REV):
    """Inert placeholders. No models, fonts, media, credentials or actual executables."""
    files = {"core.txt": b"inert core", "assets/a.font": b"font sample",
             "assets/b.table": b"tokenizer sample", "assets/c.codec": b"codec sample"}
    notices = {"LICENSE": (BASE / "LICENSE").read_bytes(), "external.txt": b"synthetic terms"}
    source = {"build.txt": b"build fixture", "install.txt": b"install fixture",
              "interface.txt": b"interface fixture", "src/core.txt": b"synthetic source " + revision.encode()}
    for area, values in [("files", files), ("notices", notices), ("source", source)]:
        for name, data in values.items():
            write(path / area / name, data)
    components = []
    for number, (name, content) in enumerate(files.items()):
        kind = ("original", "font", "tokenizer", "codec")[number]
        terms = "LICENSE" if number == 0 else "external.txt"
        components.append({
            "name": "synthetic-" + kind,
            "version": f"1.0.{number}",
            "origin": "synthetic-inputs",
            "revision": revision if not number else str(number) * 40,
            "kind": kind,
            "license": "AGPL-3.0-only" if not number else "MIT",
            "changes": "unmodified",
            "files": {name: hash_bytes(content)},
            "notices": {terms: hash_bytes(notices[terms])},
        })
    identifiers = {"revision": revision, "schema": 1, "channel": "synthetic",
                   "target": "offline", "artifact_sha256": index(files)}
    materials = {"build": ["build.txt"], "install": ["install.txt"], "interfaces": ["interface.txt"]}
    offer = {"revision": revision, "url": f"https://source.invalid/revisions/{revision}/source",
             "source_sha256": index(source), "notice_sha256": index(notices), "materials": materials}
    policy = [dict(c, decision="reviewed", review_sha256=hash_bytes(c["name"].encode()))
              for c in components]
    dump(path / "bom.json", dict(identifiers, components=list(reversed(components))))
    dump(path / "offer.json", dict(identifiers, source=offer))
    return dump(path / "ledger.json", dict(identifiers, source=offer, components=policy))


def invoke(*args):
    return subprocess.run([sys.executable, "-I", "-B", str(CLI), *map(str, args)],
                          cwd=HERE, capture_output=True, check=False, timeout=35)


class PacketTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory(prefix=MARKER)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.packet = self.root / "capture"
        self.pin = build(self.packet)

    def call(self, status=1, reason=None):
        result = invoke("packet", "--input", self.packet, "--ledger-sha256", self.pin)
        self.assertEqual(result.returncode, status, result.stdout)
        self.assertEqual(result.stderr, b"")
        self.assertNotIn(MARKER.encode(), result.stdout)
        view = json.loads(result.stdout)
        self.assertIs(view["distribution_allowed"], False)
        self.assertEqual(view["result"], "MATCH" if status == 0 else "HOLD")
        if reason:
            self.assertEqual(view.get("reason"), reason)
        return result.stdout

    def change(self, file, edit, *, repin=False):
        path = self.packet / (file + ".json")
        value = read(path)
        edit(value)
        fingerprint = dump(path, value)
        if repin:
            self.assertEqual(file, "ledger")
            self.pin = fingerprint

    def both(self, edit):
        self.change("ledger", edit, repin=True)
        self.change("bom", edit)

    def both_source(self, edit):
        self.change("ledger", lambda x: edit(x["source"]), repin=True)
        self.change("offer", lambda x: edit(x["source"]))

    def reset(self):
        self.pin = build(self.packet)

    def test_complete_unordered_bom(self):
        before = files_at(self.packet)
        result = json.loads(self.call(0))
        self.assertEqual(result["components"], 4)
        self.assertEqual(result["files"], 4)
        self.assertEqual(result["notices"], 2)
        self.assertEqual(result["source_files"], 4)
        self.assertEqual(result["revision"], REV)
        self.assertEqual(result["artifact_sha256"], index(files_at(self.packet / "files")))
        self.assertEqual(result["ledger_sha256"], self.pin)
        self.assertEqual(files_at(self.packet), before)

    def test_every_unmatched_asset_holds(self):
        for kind in ("font", "tokenizer", "codec"):
            with self.subTest(kind=kind):
                self.reset()
                def remove(row):
                    row["components"] = [c for c in row["components"] if c["kind"] != kind]
                self.both(remove)
                self.call(reason="file-coverage")

    def test_actual_file_missing_changed_or_unlisted(self):
        extra = self.packet / "files" / "unexpected"
        write(extra, b"unmapped")
        self.call(reason="file-coverage")
        extra.unlink()
        path = self.packet / "files" / "assets" / "b.table"
        path.unlink()
        self.call(reason="file-coverage")
        write(path, b"tokenizer samplE")
        self.call(reason="file-coverage")

    def test_component_version_owner_and_changes(self):
        for key, wrong in [("version", "1.0.9"), ("origin", "unreviewed"),
                           ("kind", "grammar"), ("changes", "3" * 64), ("revision", OLDER)]:
            with self.subTest(key=key):
                self.reset()
                self.change("bom", lambda data: data["components"][0].update({key: wrong}))
                self.call(reason="component-drift")

    def test_replaced_ledger_requires_external_pin(self):
        self.change("ledger", lambda data: data["components"][0].update(license="MIT"))
        self.call(reason="unreviewed-ledger")
        self.pin = hash_bytes((self.packet / "ledger.json").read_bytes())
        self.call(reason="original-rights")

    def test_no_blanket_reference_approval(self):
        def mark(data):
            for component in data["components"]:
                if component["kind"] == "font":
                    component.update(origin="pinned-reference", kind="reference")
        self.both(mark)
        self.call(reason="reference-rights")
        def mimic(data):
            for component in data["components"]:
                if component["kind"] == "reference":
                    component.update(version="19.9.1", revision="a1f4b2567db4f911da9f62486a7c2030d35055d2",
                                     notices={"reference-MIT.txt": "16c45f9d667442781f03fa198914cc39abcaa48ec5ed8f644643e554ca2fbf63"})
        self.both(mimic)
        self.call(reason="reference-import-not-cleared")

    def test_all_license_alternatives_need_known_terms(self):
        for terms in ("MIT AND UNKNOWN", "MIT OR NOASSERTION", "none OR MIT",
                      "MIT AND unlicensed", "LicenseRef-Unresolved", "MIT OR Missing-Term"):
            with self.subTest(terms=terms):
                self.reset()
                def marking(data):
                    next(x for x in data["components"] if x["kind"] == "font")["license"] = terms
                self.both(marking)
                self.call(reason="component-license")

    def test_reserved_origin_preserves_the_import_fence(self):
        for change in ({"origin": "Pinned-Reference"}, {"origin": "PINNED-REFERENCE"},
                       {"origin": "pinned-reference"},
                       {"revision": "a1f4b2567db4f911da9f62486a7c2030d35055d2"}):
            with self.subTest(change=change):
                self.reset()
                def marking(data):
                    next(x for x in data["components"] if x["kind"] == "font").update(change)
                self.both(marking)
                self.call(reason="reference-rights")

    def test_explicit_supported_expression(self):
        def marking(data):
            next(x for x in data["components"] if x["kind"] == "font")["license"] = "MIT OR Apache-2.0"
        self.both(marking)
        self.call(0)

    def test_unexplained_original_revision(self):
        def alter(data):
            next(x for x in data["components"] if x["kind"] == "original")["revision"] = OLDER
        self.both(alter)
        self.call(reason="original-revision")

    def test_unresolved_covered_source(self):
        self.change("ledger", lambda data: data["components"][2].update(name="axe-core"), repin=True)
        self.call(reason="conflicting-covered-source")

    def test_holds_and_absent_reviews(self):
        for update in ({"decision": "pending"}, {"review_sha256": None},
                       {"review_sha256": "0" * 64}, {"review_sha256": "bad"}):
            self.reset()
            self.change("ledger", lambda d: d["components"][1].update(update), repin=True)
            self.call(reason="component-hold")

    def test_unknown_license_and_duplicate_claim(self):
        self.change("ledger", lambda d: d["components"][1].update(license="NOASSERTION"), repin=True)
        self.call(reason="component-license")
        self.reset()
        self.change("bom", lambda d: d["components"].append(d["components"][0]))
        self.call(reason="duplicate-component")
        self.reset()
        self.change("bom", lambda d: d["components"][1].update(files=d["components"][0]["files"]))
        self.call(reason="unexplained-ownership")

    def test_nested_notice_missing_changed_or_conflicting(self):
        path = self.packet / "notices" / "external.txt"
        path.unlink()
        self.call(reason="notice-coverage")
        write(path, b"synthetic termS")
        self.call(reason="notice-coverage")
        self.reset()
        self.change("bom", lambda d: d["components"][1].update(notices={"external.txt": "a" * 64}))
        self.call(reason="conflicting-notice")

    def test_transfer_and_target_drift(self):
        for field, value in [("target", "other"), ("channel", "other"),
                             ("revision", OLDER), ("artifact_sha256", "3" * 64)]:
            self.reset()
            self.change("bom", lambda data: data.update({field: value}))
            self.call(reason="candidate-drift")
            self.reset()
            self.change("offer", lambda data: data.update({field: value}))
            self.call(reason="offer-target")

    def test_all_records_agree_on_wrong_bytes(self):
        self.both(lambda data: data.update(artifact_sha256="a" * 64))
        self.change("offer", lambda data: data.update(artifact_sha256="a" * 64))
        self.call(reason="artifact-drift")

    def test_wrong_live_source_even_when_available(self):
        self.change("offer", lambda data: data["source"].update(url="https://source.invalid/" + OLDER))
        self.call(reason="offer-drift")
        self.both_source(lambda data: data.update(url="https://source.invalid/" + OLDER))
        self.call(reason="source-revision")

    def test_source_link_shape(self):
        for wrong in ["http://source.invalid/" + REV, "https://source.invalid/stable",
                      "https://source.invalid/" + REV + "?v=" + OLDER,
                      "https://source.invalid/" + REV + "/" + OLDER,
                      "https://source.invalid/" + REV + "/../archive",
                      "https://source.invalid/" + REV + "%2farchive"]:
            with self.subTest(value=wrong):
                self.reset()
                self.both_source(lambda data: data.update(url=wrong))
                self.call()

    def test_source_bytes_and_install_material(self):
        write(self.packet / "source" / "install.txt", b"changed")
        self.call(reason="source-bytes")
        self.reset()
        self.both_source(lambda data: data["materials"].update(install=["absent.txt"]))
        self.call(reason="source-materials")
        self.reset()
        self.both_source(lambda data: data["materials"].update(interfaces=[]))
        self.call(reason="source-materials")

    def test_excluded_source_input(self):
        write(self.packet / "source" / "environment.dump", b"inert")
        new_hash = index(files_at(self.packet / "source"))
        self.both_source(lambda data: data.update(source_sha256=new_hash))
        self.call(reason="excluded-source-material")

    def test_mixed_revision_promotion_and_rollback(self):
        prior = self.call(0)
        saved = (self.packet / "offer.json").read_bytes()
        self.pin = build(self.packet, OLDER)
        self.assertNotEqual(prior, self.call(0))
        write(self.packet / "offer.json", saved)
        self.call(reason="offer-target")
        self.reset()
        self.assertEqual(self.call(0), prior)

    def test_refuse_cutoff_then_identical_recovery(self):
        initial = self.call(0)
        original = files_at(self.packet)
        for file in ("bom.json", "ledger.json", "offer.json"):
            path = self.packet / file
            write(path, original[file][:-8])
            before = files_at(self.packet)
            self.call()
            self.assertEqual(files_at(self.packet), before)
            write(path, original[file])
            self.assertEqual(initial, self.call(0))
            self.assertEqual(files_at(self.packet), original)

    def test_duplicate_key_and_unknown_schema(self):
        path = self.packet / "bom.json"
        path.write_bytes(b'{"schema":1,' + path.read_bytes()[1:])
        self.call(reason="duplicate-field")
        for wrong in [True, 1.0, None, 2]:
            self.reset()
            self.change("bom", lambda data: data.update(schema=wrong))
            self.call(reason="schema")
        self.reset()
        self.change("bom", lambda data: data.update(extra=MARKER))
        self.call(reason="schema")

    def test_path_variants_and_ambiguous_names(self):
        for name in ("../shadow", "assets//test", "a\\b", "/root", "nul.txt", "directory./a"):
            self.reset()
            self.change("bom", lambda d: d["components"][0].update(files={name: "a" * 64}))
            self.call()
        self.reset()
        self.change("bom", lambda d: d["components"][0].update(files={"CORE.txt": "b" * 64,
                                                                      "core.txt": "b" * 64}))
        self.call(reason="file-map")

    def test_unexpected_capture_is_not_ignored(self):
        write(self.packet / "extra.json", b"{}")
        self.call(reason="packet-members")

    def test_links_are_not_package_bytes(self):
        path = self.packet / "files" / "core.txt"
        path.rename(self.root / "other")
        path.symlink_to(self.root / "other")
        self.call(reason="file-type")
        path.unlink()
        os.link(self.root / "other", path)
        self.call(reason="file-type")

    def test_missing_inputs_and_malformed_arguments(self):
        missing = invoke("packet", "--input", self.root / MARKER, "--ledger-sha256", self.pin)
        self.assertEqual(missing.returncode, 1)
        ambiguous = invoke("packet", "--input", self.packet, "--ledger", self.pin)
        self.assertEqual(ambiguous.returncode, 2)
        duplicate = invoke("packet", "--input", self.root, "--input", self.packet,
                           "--ledger-sha256", self.pin)
        self.assertEqual(duplicate.returncode, 2)
        for result in (missing, ambiguous, duplicate):
            self.assertNotIn(MARKER.encode(), result.stdout + result.stderr)
            self.assertIs(json.loads(result.stdout)["distribution_allowed"], False)


if __name__ == "__main__":
    result = unittest.main(verbosity=2, exit=False).result
    valid = (result.wasSuccessful() and result.testsRun == 27 and not result.skipped
             and not result.expectedFailures and not result.unexpectedSuccesses)
    raise SystemExit(0 if valid else 1)
