class Main:
    @staticmethod
    def main() -> None:
        light: Light = Light()
        light.toggle()
        light.toggle()
        light.toggle()


if __name__ == "__main__":
    Main.main()
