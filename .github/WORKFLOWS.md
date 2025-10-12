# GitHub Actions Workflows

This directory contains CI/CD workflows for the Textual TUI Apps project.

## Workflows

All workflows use **Hatch** for consistent cross-platform development and build processes.

### 🚀 release.yml - Build and Release Packages

**Triggers:** When a version tag is pushed (e.g., `v1.0.2`)

**Purpose:** Automatically builds both packages using Hatch and creates a GitHub Release with distribution files.

**Tools:** Hatch (cross-platform)

**Outputs:**

- GitHub Release with wheel and source distribution files
- Artifacts available for download from Actions tab

### 🧪 ci.yml - Continuous Integration

**Triggers:** On push/PR to `main` or `develop` branches

**Purpose:** Runs comprehensive tests, linting, type checking, and security scans across all target platforms.

**Test Matrix:**

- OS: Ubuntu, Windows, macOS
- Python: 3.11, 3.12, 3.13, 3.14

**Jobs:**

- **test**: Runs pytest with coverage using Hatch
- **lint**: Runs Ruff linting, Mypy type checking, and format validation using Hatch
- **security**: Runs Safety and Bandit security scans
- **build**: Validates project structure and module imports

**Tools:** Hatch (cross-platform)

### 🧪 build-test.yml - Build and Test

**Triggers:** On push to `main` or pull requests

**Purpose:** Tests that packages build correctly using Hatch across multiple platforms and Python versions.

**Test Matrix:**

- OS: Ubuntu, Windows, macOS
- Python: 3.11, 3.12, 3.13, 3.14

**Tools:** Hatch (cross-platform)

### 🔒 bandit.yml - Security Scanning

**Triggers:** On push/PR to `main`, scheduled weekly

**Purpose:** Runs Bandit security linter to detect common security issues in Python code.

**Tools:** Third-party Bandit action (not using Hatch)

## Usage

### Creating a Release

1. Update version in `VERSION` and both `pyproject.toml` files
2. Commit and push to main
3. Create and push a version tag:

   ```bash
   git tag v1.0.2
   git push origin v1.0.2
   ```

4. GitHub Actions will automatically build and release

### Version Bumping with Hatch

```bash
# Choose one bump type
hatch version patch   # X.Y.(Z+1)
hatch version minor   # X.(Y+1).0
hatch version major   # (X+1).0.0

# Tag and push
git add VERSION
git commit -m "Bump version to $(cat VERSION)"
git tag v$(cat VERSION)
git push origin main
git push origin v$(cat VERSION)
```

## Hatch Integration

All CI workflows use Hatch for consistent, cross-platform builds and testing.

### Cross-Platform Support

Hatch automatically handles platform differences using context formatting:

- **PYTHONPATH**: Uses `{;}` formatter that converts to `;` on Windows, `:` on Unix
- **Single environment**: No need for separate Windows/Linux environments
- **Same commands everywhere**: `hatch run <command>` works on all platforms

### Common Hatch Commands in CI

```yaml
# Tests
hatch run test              # All platforms

# Linting and Type Checking
hatch run lint              # Ruff linter
hatch run typecheck         # Mypy type checker
hatch run format --check    # Ruff formatter

# Building Packages
hatch run build-task        # All platforms
hatch run build-budget      # All platforms
hatch run build-all         # All platforms
```

### Benefits

- **Consistent environments**: Same PYTHONPATH setup across all platforms via `{;}` formatter
- **Reproducible builds**: Hatch manages dependencies and Python versions
- **Simpler workflows**: No platform-specific conditionals needed
- **Cross-platform**: Automatic path separator handling without separate environments

## Artifacts

Build artifacts are available:

- **From Actions tab:** Download `packages.zip` from the successful action run
- **From Releases page:** Download individual `.whl` or `.tar.gz` files

## Local Testing

You can run the same commands locally to verify CI will pass:

```bash
# Run tests (works on all platforms)
hatch run test

# Run all QA checks
hatch run lint
hatch run typecheck
hatch run format --check

# Build packages
hatch run build-all
```
