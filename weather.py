import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    # ヘルプと引数不足のエラーで、入力欄を「都市名」と表示する。
    parser.add_argument("city", metavar="都市名")
    args = parser.parse_args()
    print(args.city)


if __name__ == "__main__":
    main()
