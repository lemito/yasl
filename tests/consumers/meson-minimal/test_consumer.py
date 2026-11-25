#!/usr/bin/env python3
from argparse import ArgumentParser
from pathlib import Path
import os
import subprocess

root = Path(__file__).resolve().parents[3]
parser = ArgumentParser()
parser.add_argument('--prefix', type=Path, default=root / 'build-readiness-meson-prefix')
args = parser.parse_args()
pkgconfig_dirs = list(args.prefix.glob('lib/pkgconfig')) + list(args.prefix.glob('lib/*/pkgconfig'))
if not pkgconfig_dirs:
    raise SystemExit(f'pkg-config directory not found below {args.prefix}')
env = dict(os.environ)
env['PKG_CONFIG_PATH'] = os.pathsep.join(str(path) for path in pkgconfig_dirs)
result = subprocess.run(
    ['pkg-config', '--cflags', '--libs', 'yasl'],
    text=True,
    capture_output=True,
    env=env,
)
if result.returncode != 0 or not result.stdout.strip():
    raise SystemExit(result.stderr or 'pkg-config returned no flags')
if str(root / 'yasl') in result.stdout:
    raise SystemExit('pkg-config points at source tree')
print('MESON PKG-CONFIG OK')
