#!/usr/bin/env python3
"""
setup_project.py
=================

Chapter Zero — Personal Productivity & Student Operating System
Enterprise Project Scaffolding Script

This script scaffolds the COMPLETE project structure for "Chapter Zero" —
every directory, placeholder file, configuration file, and documentation
folder needed across the full 8-week development cycle. It is designed to
be run exactly once at the start of the project (though it is fully
idempotent and safe to re-run at any time).

Design principles
------------------
- The entire folder/file tree is represented as nested data structures
  (dictionaries and lists), NOT as hundreds of hardcoded os.makedirs() or
  open() calls. A single recursive traversal walks this data model and
  creates everything.
- Existing files and folders are NEVER overwritten or modified — they are
  detected and skipped.
- Cross-platform: built entirely on pathlib.Path, so it behaves identically
  on Windows, macOS, and Linux.
- Every folder receives a `.gitkeep` placeholder (unless it already
  contains files) so that empty directories survive git's tracking model.
- A detailed run summary (created / skipped / warnings / errors / timing)
  is printed at the end, and the full run is also written to a log file
  under the generated `logs/` directory.

Usage
-----
    python3 setup_project.py

Requires Python 3.12 or newer.

Author: Senior Software Architect / Automation Engineering
Version: 1.0
"""

from __future__ import annotations

import logging
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Final

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

PROJECT_NAME: Final[str] = "Chapter Zero"
PROJECT_VERSION: Final[str] = "1.0"
PROJECT_TYPE: Final[str] = "Personal Productivity & Student Operating System"
DEVELOPMENT_CYCLE: Final[str] = "8 Weeks"
PROJECT_ARCHITECTURE: Final[str] = "Feature-Based Modular Architecture"

MIN_PYTHON_VERSION: Final[tuple[int, int]] = (3, 12)

# Root directory in which the project tree will be created.
# Defaults to the directory this script lives in.
PROJECT_ROOT: Final[Path] = Path(__file__).resolve().parent

GITKEEP_FILENAME: Final[str] = ".gitkeep"
LOG_DIRECTORY_NAME: Final[str] = "logs"
LOG_FILENAME: Final[str] = "setup_project.log"

BANNER_WIDTH: Final[int] = 70


# ---------------------------------------------------------------------------
# Data Model: Folder Structure
# ---------------------------------------------------------------------------
#
# The tree is represented as a nested dictionary. Each key is a folder name;
# each value is either another dictionary (a subfolder) or an empty
# dictionary (a leaf folder with no children). This mirrors the
# `folder_structure.modules` specification and is walked recursively by
# `ProjectScaffolder._create_tree`.

FOLDER_TREE: Final[dict] = {
    "app": {},
    "components": {
        "ui": {},
        "layout": {},
        "shared": {},
        "forms": {},
        "navigation": {},
        "feedback": {},
    },
    "features": {
        "core-workspace": {
            "dashboard": {},
            "planner": {},
            "focus-mode": {},
            "pomodoro": {},
            "widgets": {},
            "notifications": {},
            "search": {},
        },
        "task-management": {
            "tasks": {},
            "subtasks": {},
            "projects": {},
            "kanban": {},
            "labels": {},
            "priorities": {},
            "archive": {},
        },
        "calendar": {
            "events": {},
            "views": {},
            "imports": {},
            "time-blocking": {},
        },
        "notes": {
            "editor": {},
            "markdown": {},
            "attachments": {},
            "templates": {},
            "notebooks": {},
            "search": {},
        },
        "fitness": {
            "workouts": {},
            "exercise-library": {},
            "weight": {},
            "water": {},
            "sleep": {},
            "habits": {},
        },
        "integrations": {
            "gmail": {},
            "google-drive": {},
            "github": {},
            "spotify": {},
            "notion": {},
        },
        "settings": {
            "appearance": {},
            "account": {},
            "backup": {},
            "preferences": {},
        },
        "future": {
            "ai": {},
            "automation": {},
            "analytics": {},
            "collaboration": {},
            "finance": {},
            "journal": {},
            "study": {},
            "business": {},
            "developer-tools": {},
            "cybersecurity": {},
        },
    },
    "hooks": {},
    "contexts": {},
    "providers": {},
    "store": {},
    "services": {},
    "lib": {},
    "utils": {},
    "config": {},
    "constants": {},
    "middleware": {},
    "styles": {},
    "types": {},
    "assets": {
        "icons": {},
        "images": {},
        "fonts": {},
    },
    "public": {
        "images": {},
        "icons": {},
    },
    "database": {
        "schemas": {},
        "migrations": {},
        "seed": {},
        "policies": {},
    },
    "supabase": {},
    "scripts": {},
    "tests": {
        "unit": {},
        "integration": {},
        "e2e": {},
        "fixtures": {},
        "mocks": {},
    },
    "docs": {
        "architecture": {},
        "api": {},
        "database": {},
        "features": {},
        "ui": {},
        "deployment": {},
        "testing": {},
        "roadmap": {},
    },
    "logs": {},
}


# ---------------------------------------------------------------------------
# Data Model: Root-Level Placeholder Files
# ---------------------------------------------------------------------------
#
# These files are created once, directly under PROJECT_ROOT. Each gets
# minimal, sensible starter content so the file is never a truly empty
# stub with zero context.

ROOT_PLACEHOLDER_FILES: Final[dict[str, str]] = {
    ".gitignore": (
        "# Dependencies\n"
        "node_modules/\n"
        ".pnp\n"
        ".pnp.js\n\n"
        "# Build outputs\n"
        ".next/\n"
        "out/\n"
        "build/\n"
        "dist/\n\n"
        "# Environment variables\n"
        ".env\n"
        ".env.local\n"
        ".env.*.local\n\n"
        "# Logs\n"
        "logs/*.log\n"
        "npm-debug.log*\n"
        "yarn-debug.log*\n"
        "yarn-error.log*\n\n"
        "# Editor / OS\n"
        ".DS_Store\n"
        ".vscode/\n"
        ".idea/\n\n"
        "# Testing\n"
        "coverage/\n\n"
        "# Supabase\n"
        ".supabase/\n"
    ),
    ".env.example": (
        "# Supabase\n"
        "NEXT_PUBLIC_SUPABASE_URL=\n"
        "NEXT_PUBLIC_SUPABASE_ANON_KEY=\n"
        "SUPABASE_SERVICE_ROLE_KEY=\n\n"
        "# App\n"
        "NEXT_PUBLIC_APP_URL=http://localhost:3000\n"
    ),
    "README.md": (
        f"# {PROJECT_NAME}\n\n"
        f"> {PROJECT_TYPE}\n\n"
        "## Overview\n\n"
        f"{PROJECT_NAME} is a personal productivity and student operating "
        "system, built with a feature-based modular architecture.\n\n"
        "## Tech Stack\n\n"
        "- **Frontend:** Next.js, React, TypeScript, Tailwind CSS, shadcn/ui\n"
        "- **Backend:** Supabase, PostgreSQL\n"
        "- **State Management:** Zustand\n"
        "- **Validation:** Zod\n"
        "- **Forms:** React Hook Form\n\n"
        "## Project Structure\n\n"
        "See `docs/architecture/` for a full breakdown of the codebase "
        "structure.\n\n"
        "## Getting Started\n\n"
        "```bash\n"
        "npm install\n"
        "npm run dev\n"
        "```\n\n"
        "## Development Cycle\n\n"
        f"This project follows a {DEVELOPMENT_CYCLE} development cycle. "
        "See `docs/roadmap/` for milestones.\n"
    ),
    "CHANGELOG.md": (
        "# Changelog\n\n"
        "All notable changes to this project will be documented in this "
        "file.\n\n"
        "The format is based on "
        "[Keep a Changelog](https://keepachangelog.com/).\n\n"
        f"## [{PROJECT_VERSION}] - Unreleased\n\n"
        "### Added\n"
        "- Initial project scaffold.\n"
    ),
    "LICENSE": (
        "All Rights Reserved\n\n"
        f"Copyright (c) {PROJECT_NAME} Project Contributors\n\n"
        "This project is currently unlicensed for public use. Replace this "
        "file with your chosen license text before distribution.\n"
    ),
    "CONTRIBUTING.md": (
        f"# Contributing to {PROJECT_NAME}\n\n"
        "## Branch Naming\n\n"
        "- `feature/<feature-name>`\n"
        "- `fix/<bug-name>`\n"
        "- `chore/<task-name>`\n\n"
        "## Commit Convention\n\n"
        "This project follows "
        "[Conventional Commits](https://www.conventionalcommits.org/).\n\n"
        "## Code Style\n\n"
        "- Run `npm run lint` before committing.\n"
        "- Run `npm run format` to apply Prettier formatting.\n"
    ),
    "package.json": (
        "{\n"
        f'  "name": "chapter-zero",\n'
        f'  "version": "{PROJECT_VERSION}.0",\n'
        '  "private": true,\n'
        '  "scripts": {\n'
        '    "dev": "next dev",\n'
        '    "build": "next build",\n'
        '    "start": "next start",\n'
        '    "lint": "eslint .",\n'
        '    "format": "prettier --write ."\n'
        "  }\n"
        "}\n"
    ),
    "tsconfig.json": (
        "{\n"
        '  "compilerOptions": {\n'
        '    "target": "ES2022",\n'
        '    "lib": ["dom", "dom.iterable", "esnext"],\n'
        '    "allowJs": true,\n'
        '    "skipLibCheck": true,\n'
        '    "strict": true,\n'
        '    "noEmit": true,\n'
        '    "esModuleInterop": true,\n'
        '    "module": "esnext",\n'
        '    "moduleResolution": "bundler",\n'
        '    "resolveJsonModule": true,\n'
        '    "isolatedModules": true,\n'
        '    "jsx": "preserve",\n'
        '    "incremental": true,\n'
        '    "paths": {\n'
        '      "@/*": ["./*"]\n'
        "    }\n"
        "  },\n"
        '  "include": ["**/*.ts", "**/*.tsx"],\n'
        '  "exclude": ["node_modules"]\n'
        "}\n"
    ),
    "next.config.ts": (
        "import type { NextConfig } from 'next';\n\n"
        "const nextConfig: NextConfig = {\n"
        "  reactStrictMode: true,\n"
        "};\n\n"
        "export default nextConfig;\n"
    ),
    "tailwind.config.ts": (
        "import type { Config } from 'tailwindcss';\n\n"
        "const config: Config = {\n"
        "  content: [\n"
        "    './app/**/*.{ts,tsx}',\n"
        "    './components/**/*.{ts,tsx}',\n"
        "    './features/**/*.{ts,tsx}',\n"
        "  ],\n"
        "  theme: {\n"
        "    extend: {},\n"
        "  },\n"
        "  plugins: [],\n"
        "};\n\n"
        "export default config;\n"
    ),
    "components.json": (
        "{\n"
        '  "$schema": "https://ui.shadcn.com/schema.json",\n'
        '  "style": "default",\n'
        '  "rsc": true,\n'
        '  "tsx": true,\n'
        '  "tailwind": {\n'
        '    "config": "tailwind.config.ts",\n'
        '    "css": "styles/globals.css",\n'
        '    "baseColor": "slate",\n'
        '    "cssVariables": true\n'
        "  },\n"
        '  "aliases": {\n'
        '    "components": "@/components",\n'
        '    "utils": "@/lib/utils"\n'
        "  }\n"
        "}\n"
    ),
    "eslint.config.mjs": (
        "import { dirname } from 'path';\n"
        "import { fileURLToPath } from 'url';\n"
        "import { FlatCompat } from '@eslint/eslintrc';\n\n"
        "const __filename = fileURLToPath(import.meta.url);\n"
        "const __dirname = dirname(__filename);\n\n"
        "const compat = new FlatCompat({ baseDirectory: __dirname });\n\n"
        "const eslintConfig = [\n"
        "  ...compat.extends('next/core-web-vitals', 'next/typescript'),\n"
        "];\n\n"
        "export default eslintConfig;\n"
    ),
    "prettier.config.js": (
        "/** @type {import('prettier').Config} */\n"
        "module.exports = {\n"
        "  semi: true,\n"
        "  singleQuote: true,\n"
        "  trailingComma: 'es5',\n"
        "  tabWidth: 2,\n"
        "  printWidth: 100,\n"
        "};\n"
    ),
    "middleware.ts": (
        "import { NextResponse } from 'next/server';\n"
        "import type { NextRequest } from 'next/server';\n\n"
        "export function middleware(request: NextRequest) {\n"
        "  return NextResponse.next();\n"
        "}\n\n"
        "export const config = {\n"
        "  matcher: ['/((?!_next/static|_next/image|favicon.ico).*)'],\n"
        "};\n"
    ),
}


# ---------------------------------------------------------------------------
# Run Statistics
# ---------------------------------------------------------------------------

@dataclass
class RunStatistics:
    """Tracks counts of every action taken during a scaffolding run."""

    folders_created: int = 0
    folders_skipped: int = 0
    files_created: int = 0
    files_skipped: int = 0
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def total_created(self) -> int:
        """Total number of new filesystem entries created."""
        return self.folders_created + self.files_created

    def total_skipped(self) -> int:
        """Total number of filesystem entries that already existed."""
        return self.folders_skipped + self.files_skipped


# ---------------------------------------------------------------------------
# Logging Setup
# ---------------------------------------------------------------------------

def configure_logging(log_file_path: Path) -> logging.Logger:
    """
    Configure and return the module-level logger.

    Logs are emitted both to the console (human-friendly, no timestamps)
    and to a persistent log file (timestamped, for later auditing).

    Args:
        log_file_path: Destination path for the persistent log file.

    Returns:
        A fully configured Logger instance.
    """
    logger = logging.getLogger("chapter_zero.setup")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(console_handler)

    try:
        log_file_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_file_path, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(
            logging.Formatter(
                "%(asctime)s | %(levelname)-8s | %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
        )
        logger.addHandler(file_handler)
    except OSError as exc:
        # If we can't write a log file, continue with console-only logging
        # rather than aborting the whole scaffold.
        logger.warning("Could not create log file at %s: %s", log_file_path, exc)

    return logger


# ---------------------------------------------------------------------------
# Core Scaffolding Engine
# ---------------------------------------------------------------------------

class ProjectScaffolder:
    """
    Builds the complete Chapter Zero project structure on disk.

    This class is the single entry point for all filesystem mutation. It
    walks the `FOLDER_TREE` data model recursively to create directories,
    seeds each directory with a `.gitkeep` file when empty, and writes the
    root-level placeholder/configuration files from `ROOT_PLACEHOLDER_FILES`.

    All operations are idempotent: existing folders and files are detected
    and skipped, never overwritten.
    """

    def __init__(self, project_root: Path, logger: logging.Logger) -> None:
        """
        Args:
            project_root: The base directory in which to scaffold the project.
            logger: Logger instance used for all status reporting.
        """
        self.project_root = project_root
        self.logger = logger
        self.stats = RunStatistics()

    # -- Public API ---------------------------------------------------------

    def run(self) -> None:
        """Execute the full scaffolding process end-to-end."""
        self.logger.info("Scaffolding folder structure...")
        self._create_tree(self.project_root, FOLDER_TREE)

        self.logger.info("")
        self.logger.info("Creating root-level configuration files...")
        self._create_root_files()

    # -- Internal helpers -----------------------------------------------------

    def _create_tree(self, parent: Path, tree: dict) -> None:
        """
        Recursively create a directory tree from a nested dictionary.

        Each key in `tree` becomes a subdirectory of `parent`. If that
        subdirectory's value is itself a non-empty dict, the function
        recurses into it. Every directory created at any depth receives a
        `.gitkeep` placeholder file (skipped if the directory already has
        contents or the file already exists).

        Args:
            parent: The directory under which to create the next level.
            tree: A nested dict representing the folder structure.
        """
        for name, subtree in tree.items():
            current_path = parent / name
            self._ensure_folder(current_path)
            self._ensure_gitkeep(current_path)

            if isinstance(subtree, dict) and subtree:
                self._create_tree(current_path, subtree)

    def _ensure_folder(self, folder_path: Path) -> None:
        """
        Create a single folder if it does not already exist.

        Args:
            folder_path: The directory to create.
        """
        try:
            if folder_path.exists():
                if folder_path.is_dir():
                    self.stats.folders_skipped += 1
                    self.logger.debug("Skipped existing folder: %s", folder_path)
                else:
                    message = (
                        f"Expected a folder but found a file at: {folder_path}"
                    )
                    self.stats.warnings.append(message)
                    self.logger.warning(message)
                return

            folder_path.mkdir(parents=True, exist_ok=True)
            self.stats.folders_created += 1
            self.logger.info("Created folder:  %s", self._relative(folder_path))

        except OSError as exc:
            message = f"Failed to create folder {folder_path}: {exc}"
            self.stats.errors.append(message)
            self.logger.error(message)

    def _ensure_gitkeep(self, folder_path: Path) -> None:
        """
        Place a `.gitkeep` file in `folder_path` if it is empty.

        Folders that already contain at least one entry are left alone —
        a `.gitkeep` is only needed to keep otherwise-empty directories
        tracked by git.

        Args:
            folder_path: The directory in which to (maybe) place .gitkeep.
        """
        gitkeep_path = folder_path / GITKEEP_FILENAME

        try:
            if gitkeep_path.exists():
                self.stats.files_skipped += 1
                self.logger.debug("Skipped existing file: %s", gitkeep_path)
                return

            # Only add .gitkeep if the directory is otherwise empty, so we
            # don't clutter folders that will soon hold real subfolders.
            has_other_contents = any(folder_path.iterdir())
            if has_other_contents:
                return

            self._write_file(gitkeep_path, "")

        except OSError as exc:
            message = f"Failed to create .gitkeep in {folder_path}: {exc}"
            self.stats.errors.append(message)
            self.logger.error(message)

    def _create_root_files(self) -> None:
        """Create every root-level placeholder/configuration file."""
        for filename, content in ROOT_PLACEHOLDER_FILES.items():
            file_path = self.project_root / filename
            self._ensure_file(file_path, content)

    def _ensure_file(self, file_path: Path, content: str) -> None:
        """
        Create a single file with given content if it does not already exist.

        Args:
            file_path: The file to create.
            content: The text content to write if the file is new.
        """
        try:
            if file_path.exists():
                self.stats.files_skipped += 1
                self.logger.debug("Skipped existing file: %s", file_path)
                return

            self._write_file(file_path, content)

        except OSError as exc:
            message = f"Failed to create file {file_path}: {exc}"
            self.stats.errors.append(message)
            self.logger.error(message)

    def _write_file(self, file_path: Path, content: str) -> None:
        """
        Write `content` to `file_path` and record the creation.

        Shared by `_ensure_file` and `_ensure_gitkeep` so that file-write
        logic and statistics bookkeeping live in exactly one place.

        Args:
            file_path: Destination file path.
            content: Text content to write.
        """
        file_path.write_text(content, encoding="utf-8")
        self.stats.files_created += 1
        self.logger.info("Created file:    %s", self._relative(file_path))

    def _relative(self, path: Path) -> str:
        """Return `path` relative to the project root, for cleaner logs."""
        try:
            return str(path.relative_to(self.project_root))
        except ValueError:
            return str(path)


# ---------------------------------------------------------------------------
# Presentation Helpers (banner, summary)
# ---------------------------------------------------------------------------

def print_banner(logger: logging.Logger) -> None:
    """Print the application banner and project metadata."""
    border = "=" * BANNER_WIDTH
    logger.info(border)
    logger.info(f"{PROJECT_NAME.upper():^{BANNER_WIDTH}}")
    logger.info(f"{'Enterprise Project Scaffolding Script':^{BANNER_WIDTH}}")
    logger.info(border)
    logger.info(f"  Project Type     : {PROJECT_TYPE}")
    logger.info(f"  Version          : {PROJECT_VERSION}")
    logger.info(f"  Architecture     : {PROJECT_ARCHITECTURE}")
    logger.info(f"  Development Cycle: {DEVELOPMENT_CYCLE}")
    logger.info(border)
    logger.info("")


def validate_python_version(logger: logging.Logger) -> None:
    """
    Ensure the running interpreter meets the minimum required version.

    Exits the process with a non-zero status code if the check fails,
    since proceeding with an unsupported interpreter could produce a
    silently broken or inconsistent project structure.

    Args:
        logger: Logger used to report the failure, if any.
    """
    current_version = sys.version_info[:2]
    if current_version < MIN_PYTHON_VERSION:
        required = ".".join(map(str, MIN_PYTHON_VERSION))
        actual = ".".join(map(str, current_version))
        logger.error(
            "Python %s or newer is required. You are running Python %s.",
            required,
            actual,
        )
        sys.exit(1)

    logger.info(
        "Python version check passed (running %s, requires %s+).",
        ".".join(map(str, current_version)),
        ".".join(map(str, MIN_PYTHON_VERSION)),
    )
    logger.info("")


def print_summary(
    logger: logging.Logger, stats: RunStatistics, elapsed_seconds: float
) -> None:
    """
    Print the final execution summary.

    Args:
        logger: Logger used for output.
        stats: Accumulated statistics from the scaffolding run.
        elapsed_seconds: Total wall-clock time the run took, in seconds.
    """
    border = "-" * BANNER_WIDTH
    logger.info("")
    logger.info(border)
    logger.info(f"{'EXECUTION SUMMARY':^{BANNER_WIDTH}}")
    logger.info(border)
    logger.info(f"  Folders created  : {stats.folders_created}")
    logger.info(f"  Folders skipped  : {stats.folders_skipped}")
    logger.info(f"  Files created    : {stats.files_created}")
    logger.info(f"  Files skipped    : {stats.files_skipped}")
    logger.info(f"  Total created    : {stats.total_created()}")
    logger.info(f"  Total skipped    : {stats.total_skipped()}")
    logger.info(f"  Warnings         : {len(stats.warnings)}")
    logger.info(f"  Errors           : {len(stats.errors)}")
    logger.info(f"  Execution time   : {elapsed_seconds:.3f} seconds")
    logger.info(border)

    if stats.warnings:
        logger.info("")
        logger.info("Warnings encountered:")
        for warning in stats.warnings:
            logger.info(f"  - {warning}")

    if stats.errors:
        logger.info("")
        logger.info("Errors encountered:")
        for error in stats.errors:
            logger.info(f"  - {error}")
        logger.info("")
        logger.info("Scaffolding completed WITH ERRORS. Review the log above.")
    else:
        logger.info("")
        logger.info(f"{PROJECT_NAME} scaffolding completed successfully.")


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------

def main() -> int:
    """
    Script entry point.

    Returns:
        Process exit code: 0 on success (even with warnings), 1 if any
        error was recorded during scaffolding.
    """
    log_file_path = PROJECT_ROOT / LOG_DIRECTORY_NAME / LOG_FILENAME
    logger = configure_logging(log_file_path)

    print_banner(logger)
    validate_python_version(logger)

    start_time = time.perf_counter()

    scaffolder = ProjectScaffolder(project_root=PROJECT_ROOT, logger=logger)
    scaffolder.run()

    elapsed_seconds = time.perf_counter() - start_time
    print_summary(logger, scaffolder.stats, elapsed_seconds)

    return 1 if scaffolder.stats.errors else 0


if __name__ == "__main__":
    sys.exit(main())
