"""Test the publish helpers that guard what reaches the public branch"""

import subprocess

import click
import pytest

from tools.publish import canonical_url, prune, sync_with_remote


def test_prune_removes_copied_along_dotfiles(tmp_path):
    """Test that .pages and .DS_Store go, at any depth, and nothing else does"""
    (tmp_path / "nested").mkdir()
    keep = [tmp_path / "index.html", tmp_path / "nested" / "pages.html"]
    drop = [
        tmp_path / ".pages",
        tmp_path / ".DS_Store",
        tmp_path / "nested" / ".pages",
    ]
    for path in keep + drop:
        path.touch()

    removed = prune(tmp_path)

    assert sorted(removed) == sorted(drop)
    assert all(path.exists() for path in keep)
    assert not any(path.exists() for path in drop)


def test_prune_is_idempotent(tmp_path):
    """Test that a second publish of an already-clean site/ is a no-op"""
    (tmp_path / "index.html").touch()

    assert prune(tmp_path) == []


def test_canonical_url_reads_the_landing_page(tmp_path):
    """Test that the canonical URL is picked up, which is the version guard"""
    (tmp_path / "index.html").write_text(
        '<link rel="canonical" href="https://documentation.eccenca.com/26.2/">',
        encoding="utf-8",
    )

    assert canonical_url(tmp_path) == "https://documentation.eccenca.com/26.2/"


def test_canonical_url_without_a_landing_page(tmp_path):
    """Test that a missing or canonical-less index.html is reported, not raised"""
    assert canonical_url(tmp_path) is None

    (tmp_path / "index.html").write_text("<html></html>", encoding="utf-8")
    assert canonical_url(tmp_path) is None


# --- sync_with_remote: the branch is brought up to date before committing ---


def git(*args, cwd):
    """Run git in CWD and return its stripped stdout"""
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout.strip()


def commit(repo, branch, name):
    """Commit a file NAME onto BRANCH in REPO without checking BRANCH out"""
    run = lambda *args, stdin=None: subprocess.run(
        ["git", *args],
        cwd=repo,
        input=stdin,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    blob = run("hash-object", "-w", "--stdin", stdin=name)
    tree = run("mktree", stdin=f"100644 blob {blob}\t{name}\n")
    parent = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", branch],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    ).stdout.strip()
    sha = run("commit-tree", tree, "-m", name, *(["-p", parent] if parent else []))
    run("update-ref", f"refs/heads/{branch}", sha)
    return sha


@pytest.fixture
def repos(tmp_path, monkeypatch):
    """A remote with a `published` branch and a clone of it, cwd in the clone"""
    for key in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv(f"GIT_{key}_NAME", "Test")
        monkeypatch.setenv(f"GIT_{key}_EMAIL", "test@example.com")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "gitconfig"))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")

    remote, local = tmp_path / "remote", tmp_path / "local"
    git("init", "--bare", "-b", "main", str(remote), cwd=tmp_path)
    git("init", "-b", "main", str(local), cwd=tmp_path)
    git("remote", "add", "origin", str(remote), cwd=local)
    commit(local, "main", "source")
    git("checkout", "--quiet", "main", cwd=local)
    commit(local, "published", "26.1")
    git("push", "--quiet", "origin", "main", "published", cwd=local)

    monkeypatch.chdir(local)
    return remote, local


def test_sync_fast_forwards_a_branch_that_is_behind(repos):
    """Test that a deploy pushed by someone else is pulled in, not overwritten"""
    remote, local = repos
    theirs = commit(remote, "published", "26.2")

    sync_with_remote("origin", "published")

    assert git("rev-parse", "published", cwd=local) == theirs


def test_sync_creates_the_branch_when_only_the_remote_has_it(repos):
    """Test that a fresh clone publishes on top of the remote branch"""
    remote, local = repos
    git("branch", "-D", "published", cwd=local)
    theirs = git("rev-parse", "published", cwd=remote)

    sync_with_remote("origin", "published")

    assert git("rev-parse", "published", cwd=local) == theirs


def test_sync_leaves_a_branch_that_is_ahead(repos):
    """Test that an unpushed local deploy survives the sync"""
    _, local = repos
    ours = commit(local, "published", "26.2")

    sync_with_remote("origin", "published")

    assert git("rev-parse", "published", cwd=local) == ours


def test_sync_refuses_a_diverged_branch(repos):
    """Test that diverged history stops the publish instead of piling on"""
    remote, local = repos
    commit(remote, "published", "26.2")
    ours = commit(local, "published", "26.3")

    with pytest.raises(click.ClickException, match="diverged"):
        sync_with_remote("origin", "published")

    assert git("rev-parse", "published", cwd=local) == ours


def test_sync_skips_a_branch_the_remote_does_not_have(repos):
    """Test that public:preview's throwaway branch publishes without a remote"""
    _, local = repos
    ours = commit(local, "publish-preview", "26.3")

    sync_with_remote("origin", "publish-preview")

    assert git("rev-parse", "publish-preview", cwd=local) == ours


def test_sync_refuses_the_checked_out_branch(repos):
    """Test that the branch is never moved under the working tree"""
    _, local = repos
    git("checkout", "--quiet", "published", cwd=local)

    with pytest.raises(click.ClickException, match="checked out"):
        sync_with_remote("origin", "published")
