# [[base]]
class Control:
    bool: bool = False

    # [[initial]]
    def off(self) -> bool:
        return self.bool == False

    def on(self) -> bool:
        return self.bool == True

    def turnOn(self) -> None:
        if self.on() or self.off():
            self.bool = True
            print("control on.")
            assert self.on()

    def turnOff(self) -> None:
        if self.on() or self.off():
            self.bool = False
            print("control off.")
            assert self.off()
