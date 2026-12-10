# [[base]]
class Power:
    bool: bool = True

    def off(self) -> bool:
        return self.bool == False

    # [[initial]]
    def on(self) -> bool:
        return self.bool == True

    def turnOn(self) -> None:
        if self.on() or self.off():
            self.bool = True
            print("power on.")
            assert self.on()

    def turnOff(self) -> None:
        if self.on() or self.off():
            self.bool = False
            print("power off.")
            assert self.off()
