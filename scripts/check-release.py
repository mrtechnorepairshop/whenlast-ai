"""Verify the preserved release and assemble a checked candidate from this checkout."""

import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from subprocess import check_output
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
RELEASE_TAG = "v1.0.0"
RELEASE_COMMIT = "98a56c9a84a8e6d27c75dc622d12ac543f3a2569"
APP = "whenlast.html"
MANIFEST = "SHA256SUMS.txt"
MEMBERS = (APP, "docs/USER_GUIDE.md", "RELEASE_NOTES.md")


def git(*args):
    return check_output(["git", *args], cwd=ROOT)


def checksums(assets):
    return "".join(f"{sha256(data).hexdigest()}  {name}\n" for name, data in assets.items()).encode()


def verify_package(source, assets, manifest, archive_name):
    if assets[APP] != source[APP] or manifest != checksums(assets):
        raise ValueError(f"{archive_name}: standalone HTML or SHA-256 manifest mismatch")
    with ZipFile(BytesIO(assets[archive_name])) as archive:
        if archive.namelist() != list(MEMBERS):
            raise ValueError(f"{archive_name}: unexpected ZIP members")
        for name in MEMBERS:
            if archive.read(name) != source[name]:
                raise ValueError(f"{archive_name}: incorrect bytes for {name}")
    print(f"{archive_name}: HTML, both SHA-256 checksums and all ZIP members verified.")


def verify_published_baseline():
    if git("rev-parse", f"refs/tags/{RELEASE_TAG}^{{commit}}").decode().strip() != RELEASE_COMMIT:
        raise ValueError(f"The {RELEASE_TAG} tag no longer points to the approved release commit")
    source = {name: git("show", f"{RELEASE_COMMIT}:{name}") for name in MEMBERS}
    folder = f"release/{RELEASE_TAG}"
    archive_name = f"whenlast-{RELEASE_TAG}.zip"
    for name in (archive_name, MANIFEST):
        if (ROOT / folder / name).read_bytes() != git("show", f"{RELEASE_COMMIT}:{folder}/{name}"):
            raise ValueError(f"{folder}/{name}: the preserved release file has changed")
    assets = {APP: source[APP], archive_name: (ROOT / folder / archive_name).read_bytes()}
    verify_package(source, assets, (ROOT / folder / MANIFEST).read_bytes(), archive_name)


def create_candidate(destination):
    destination.mkdir(parents=True, exist_ok=True)
    source = {name: (ROOT / name).read_bytes() for name in MEMBERS}
    archive_name = "whenlast-ci.zip"
    (destination / APP).write_bytes(source[APP])
    with ZipFile(destination / archive_name, "w") as archive:
        for name, data in source.items():
            item = ZipInfo(name)
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    assets = {name: (destination / name).read_bytes() for name in (APP, archive_name)}
    (destination / MANIFEST).write_bytes(checksums(assets))
    verify_package(source, assets, (destination / MANIFEST).read_bytes(), archive_name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="output directory outside the repository")
    destination = parser.parse_args().destination.resolve()
    if destination.is_relative_to(ROOT / "release"):
        parser.error("Choose a destination outside the preserved release directory")
    verify_published_baseline()
    create_candidate(destination)
