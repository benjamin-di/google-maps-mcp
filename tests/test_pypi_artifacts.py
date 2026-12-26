"""Publication must not accept skipped uploads with different existing bytes."""

import hashlib
import importlib.util
import json
import tomllib
from copy import deepcopy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("verify_pypi", ROOT / "scripts/verify-pypi.py")
assert spec and spec.loader
publisher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publisher)


def fixture(tmp_path):
    files = {
        "google_maps_keyless_mcp-1.2.3-py3-none-any.whl": b"synthetic-wheel",
        "google_maps_keyless_mcp-1.2.3.tar.gz": b"synthetic-source",
    }
    for name, data in files.items():
        (tmp_path / name).write_bytes(data)
    expected = {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}
    metadata = {
        "info": {
            "name": "google-maps-keyless-mcp",
            "version": "1.2.3",
            "description": "<!-- mcp-name: io.github.benjamin-di/google-maps-mcp -->",
        },
        "urls": [
            {"filename": name, "digests": {"sha256": digest}, "yanked": False} for name, digest in expected.items()
        ],
    }
    return expected, metadata


def test_exact_tested_distributions_are_required(tmp_path):
    expected, metadata = fixture(tmp_path)
    assert publisher.distribution_hashes(tmp_path, "1.2.3") == expected
    publisher.verify(metadata, "1.2.3", expected)
    for version in ("../other", "v1.2.3", "1.2.3/extra"):
        with pytest.raises(ValueError):
            publisher.distribution_hashes(tmp_path, version)
    (tmp_path / "other.whl").write_bytes(b"unexpected")
    with pytest.raises(ValueError):
        publisher.distribution_hashes(tmp_path, "1.2.3")


@pytest.mark.parametrize(
    "change",
    [
        "version",
        "package",
        "marker",
        "missing",
        "duplicate",
        "extra_wheel",
        "bad_row",
        "bad_filename",
        "yanked",
        "hash",
        "malformed",
    ],
)
def test_drifted_pypi_metadata_refuses(change, tmp_path):
    expected, original = fixture(tmp_path)
    metadata = deepcopy(original)
    if change == "version":
        metadata["info"]["version"] = "1.2.4"
    elif change == "package":
        metadata["info"]["name"] = "other-package"
    elif change == "marker":
        metadata["info"]["description"] = "<!-- mcp-name: io.github.benjamin-di/google-maps-mcp-other -->"
    elif change == "missing":
        metadata["urls"].pop()
    elif change == "duplicate":
        metadata["urls"].append(deepcopy(metadata["urls"][0]))
    elif change == "extra_wheel":
        extra = deepcopy(metadata["urls"][0])
        extra["filename"] = "google_maps_keyless_mcp-1.2.3-cp312-cp312-manylinux_2_28_x86_64.whl"
        metadata["urls"].append(extra)
    elif change == "bad_row":
        metadata["urls"][0] = None
    elif change == "bad_filename":
        metadata["urls"][0]["filename"] = []
    elif change == "yanked":
        metadata["urls"][0]["yanked"] = True
    elif change == "hash":
        metadata["urls"][0]["digests"]["sha256"] = "0" * 64
    else:
        metadata["urls"][0]["digests"] = None
    with pytest.raises(ValueError):
        publisher.verify(metadata, "1.2.3", expected)


def test_registry_installs_the_current_stdio_entrypoint():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    manifest = json.loads((ROOT / "server.json").read_text())
    (package,) = manifest["packages"]
    assert manifest["repository"]["url"] == project["urls"]["Repository"]
    assert manifest["name"] == "io.github.benjamin-di/google-maps-mcp"
    assert manifest["version"] == package["version"] == project["version"]
    assert package["registryType"] == "pypi" and package["runtimeHint"] == "uvx"
    assert package["identifier"] == project["name"] and project["name"] in project["scripts"]
    assert package["transport"] == {"type": "stdio"}
    assert package["packageArguments"] == [{"type": "named", "name": "--transport", "value": "stdio"}]
    assert f"<!-- mcp-name: {manifest['name']} -->" in (ROOT / "README.md").read_text().splitlines()
