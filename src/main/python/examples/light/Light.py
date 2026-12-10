class Light:
    power: Power = Power()
    control: Control = Control()

    # [[initial]]
    def off(self) -> bool:
        return self.power.off() or self.control.off()

    def on(self) -> bool:
        return self.power.on() and self.control.on()

    def toggle(self) -> None:
        if self.off():
            seq(lambda: self.power.turnOn(), lambda: self.control.turnOn())
            assert self.on()
        elif self.on():
            par(lambda: self.power.turnOff(), lambda: self.control.turnOff())
            assert self.off()
