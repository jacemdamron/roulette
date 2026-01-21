"""Colors class:reset all colors with colors.reset; two
subclasses Fg for foreground
and Bg for background; use as subclass.colorname.
i.e. Fg.red or Bg.green also, the generic bold, disable,
underline, reverse, strike through,
and invisible work with the main class i.e. colors.bold"""

class Colors:
    reset = "\033[0m"
    bold = "\033[01m"
    disable = "\033[02m"
    underline = "\033[04m"
    reverse = "\033[07m"
    strikethrough = "\033[09m"
    invisible = "\033[08m"


class Fg:
    black = "\033[30m"
    red = "\033[31m"
    green = "\033[32m"
    orange = "\033[33m"
    blue = "\033[34m"
    purple = "\033[35m"
    cyan = "\033[36m"
    lightGrey = "\033[37m"
    darkGrey = "\033[90m"
    lightRed = "\033[91m"
    lightGreen = "\033[92m"
    yellow = "\033[93m"
    lightBlue = "\033[94m"
    pink = "\033[95m"
    lightCyan = "\033[96m"


class Bg:
    black = "\033[40m"
    red = "\033[41m"
    green = "\033[42m"
    orange = "\033[43m"
    blue = "\033[44m"
    purple = "\033[45m"
    cyan = "\033[46m"
    lightGrey = "\033[47m"


# print(Bg.green, "SKk", Fg.red, "test")
# print(Bg.lightGrey, "SKk", Fg.red, "test2")
