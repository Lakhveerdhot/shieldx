from app.recon.engine import ReconEngine
from app.recon.report import ReconReport


def main():

    target = input("Target: ").strip()

    engine = ReconEngine()

    result = engine.run(target)

    ReconReport.print(result)


if __name__ == "__main__":
    main()