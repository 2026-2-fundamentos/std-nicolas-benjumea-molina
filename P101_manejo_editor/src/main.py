import shutil
import string
import time
from pathlib import Path

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
DATA_FOLDER = ACTIVITY_DIR / "data"
INPUT_FOLDER = ACTIVITY_DIR / "temp" / "input"
OUTPUT_FOLDER = ACTIVITY_DIR / "temp" / "output"
SUBMISSION_FOLDER = ACTIVITY_DIR / "submission"


def reset_folder(folder):
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True, exist_ok=True)


def generate_file_copies(repetitions):
    files = sorted(DATA_FOLDER.glob("*.txt"))
    if not files:
        raise FileNotFoundError(f"No se encontraron archivos de texto en {DATA_FOLDER}")
    for source in files:
        text = source.read_text(encoding="utf-8")
        for index in range(1, repetitions + 1):
            destination = INPUT_FOLDER / f"{source.stem}_{index:05d}.txt"
            destination.write_text(text, encoding="utf-8")


def mapper(sequence):
    translation = str.maketrans("", "", string.punctuation)
    pairs = []
    for _, line in sequence:
        words = line.lower().translate(translation).split()
        pairs.extend((word, 1) for word in words)
    return pairs


def reducer(pairs_sequence):
    result = []
    for key, value in pairs_sequence:
        if result and result[-1][0] == key:
            result[-1] = (key, result[-1][1] + value)
        else:
            result.append((key, value))
    return result


def hadoop(input_folder, output_folder, mapper_fn, reducer_fn):
    sequence = []
    for file in sorted(input_folder.glob("*.txt")):
        with file.open(encoding="utf-8") as source:
            sequence.extend((str(file), line) for line in source)
    pairs = sorted(mapper_fn(sequence))
    result = reducer_fn(pairs)
    output_folder.mkdir(parents=True)
    with (output_folder / "part-00000").open("w", encoding="utf-8", newline="\n") as output:
        for key, value in result:
            output.write(f"{key}\t{value}\n")
    (output_folder / "_SUCCESS").write_text("", encoding="utf-8")


def copy_output_to_submission(output_folder, submission_folder):
    submission_folder.mkdir(parents=True, exist_ok=True)
    for existing in submission_folder.iterdir():
        if existing.is_file() and existing.name != ".gitkeep":
            existing.unlink()
    for file in output_folder.iterdir():
        if file.is_file():
            shutil.copy2(file, submission_folder / file.name)


def main():
    reset_folder(INPUT_FOLDER)
    if OUTPUT_FOLDER.exists():
        shutil.rmtree(OUTPUT_FOLDER)
    start_time = time.time()
    generate_file_copies(1000)
    hadoop(INPUT_FOLDER, OUTPUT_FOLDER, mapper, reducer)
    copy_output_to_submission(OUTPUT_FOLDER, SUBMISSION_FOLDER)
    print(f"Tiempo de ejecución: {time.time() - start_time:.2f} segundos")


if __name__ == "__main__":
    main()
