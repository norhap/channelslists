#!/usr/bin/env python3
import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def changed_files():
	def git(*args):
		result = subprocess.run(
			["git", "-C", str(ROOT), *args], check=True,
			stdout=subprocess.PIPE, stderr=subprocess.PIPE,
		)
		return {item.decode("utf-8") for item in result.stdout.split(b"\0") if item}

	return (
		git("diff", "--name-only", "--no-renames", "-z", "--")
		| git("diff", "--cached", "--name-only", "--no-renames", "-z", "HEAD", "--")
		| git("ls-files", "--others", "--exclude-standard", "-z", "--")
	)


def update_dates(date, paths):
	if not re.fullmatch(r"\d{2}-\d{2}-\d{4}", date):
		raise ValueError("La fecha debe tener el formato DD-MM-AAAA.")
	new_date = datetime.strptime(date, "%d-%m-%Y")
	names = set()
	for path in paths:
		parts = path.split("/")
		if len(parts) >= 2 and parts[0].startswith("Sorys-") and "actualizacion" not in parts[-1]:
			names.add(parts[0])
	if not names:
		print("No se han encontrado cambios en listas Sorys respecto a HEAD.")
		return

	updates = []
	for name in sorted(names):
		directory = ROOT / name
		if not directory.is_dir() or directory.is_symlink():
			raise ValueError("La carpeta de lista no existe o es un enlace: " + name)
		files = sorted(directory.glob("*actualizacion*"))
		if len(files) > 1:
			raise ValueError("Hay varios archivos de fecha en " + name)
		target = files[0] if files else directory / "actualizacion"
		if target.is_symlink():
			raise ValueError("El archivo de fecha es un enlace: " + str(target))
		if target.exists():
			old = target.read_text(encoding="utf-8").strip()
			if not re.fullmatch(r"\d{2}-\d{2}-\d{4}", old):
				raise ValueError("Fecha existente no válida en " + str(target))
			if new_date < datetime.strptime(old, "%d-%m-%Y"):
				raise ValueError("La fecha indicada es anterior a la de " + name)
			if target.relative_to(ROOT).as_posix() in paths and old != date:
				raise ValueError("La fecha ya tiene cambios pendientes en " + name + "; revísalos antes de continuar")
		updates.append((name, target))

	for name, target in updates:
		target.write_text(date + "\n", encoding="utf-8")
		print(name + ": " + date)
	print("Revisa los cambios y añade las carpetas modificadas al commit.")


def main():
	parser = argparse.ArgumentParser(description="Actualiza las fechas de las listas Sorys modificadas respecto al último commit.")
	parser.add_argument("fecha", help="Fecha publicada por Sorys, en formato DD-MM-AAAA")
	args = parser.parse_args()
	try:
		update_dates(args.fecha, changed_files())
	except (OSError, ValueError, UnicodeError, subprocess.CalledProcessError) as err:
		if isinstance(err, subprocess.CalledProcessError):
			detail = err.stderr.decode("utf-8", errors="replace").strip()
			print("Error al consultar Git: " + detail, file=sys.stderr)
		else:
			print("Error: " + str(err), file=sys.stderr)
		return 1
	return 0


if __name__ == "__main__":
	sys.exit(main())
