"""Physics Helper: small formulas for oscillations, waves and sound.

All values use SI units (kg, m, s, Hz, N/m, degrees Celsius).
Run it from the command line or import the functions in your own code.
"""

import argparse
import math

G = 9.8  # acceleration due to gravity in m/s^2


def _check_positive(value, name):
    """Stop with a clear message if a value is zero or negative."""
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")


def spring_period(mass, spring_constant):
    """Time period of a mass on a spring: T = 2 * pi * sqrt(m / k)."""
    _check_positive(mass, "mass")
    _check_positive(spring_constant, "spring constant")
    return 2 * math.pi * math.sqrt(mass / spring_constant)


def pendulum_period(length, g=G):
    """Time period of a simple pendulum: T = 2 * pi * sqrt(L / g)."""
    _check_positive(length, "length")
    _check_positive(g, "g")
    return 2 * math.pi * math.sqrt(length / g)


def frequency_from_period(period):
    """Frequency from time period: f = 1 / T."""
    _check_positive(period, "period")
    return 1 / period


def period_from_frequency(frequency):
    """Time period from frequency: T = 1 / f."""
    _check_positive(frequency, "frequency")
    return 1 / frequency


def wave_speed(frequency, wavelength):
    """Speed of a wave: v = f * wavelength."""
    _check_positive(frequency, "frequency")
    _check_positive(wavelength, "wavelength")
    return frequency * wavelength


def sound_speed_in_air(celsius):
    """Speed of sound in air: v = 331 + 0.6 * T (T in degrees Celsius)."""
    return 331 + 0.6 * celsius


def build_parser():
    """Set up the command line options."""
    parser = argparse.ArgumentParser(
        description="Simple physics calculator (SI units)."
    )
    commands = parser.add_subparsers(dest="command", required=True)

    spring = commands.add_parser("spring", help="period of a mass on a spring")
    spring.add_argument("mass", type=float, help="mass in kg")
    spring.add_argument("k", type=float, help="spring constant in N/m")

    pendulum = commands.add_parser("pendulum", help="period of a simple pendulum")
    pendulum.add_argument("length", type=float, help="length in m")

    freq = commands.add_parser("frequency", help="frequency from time period")
    freq.add_argument("period", type=float, help="time period in s")

    wave = commands.add_parser("wave", help="wave speed from f and wavelength")
    wave.add_argument("frequency", type=float, help="frequency in Hz")
    wave.add_argument("wavelength", type=float, help="wavelength in m")

    sound = commands.add_parser("sound", help="speed of sound in air")
    sound.add_argument("celsius", type=float, help="air temperature in degrees C")

    return parser


def main(argv=None):
    """Read the command, do the calculation and print the answer."""
    args = build_parser().parse_args(argv)

    try:
        if args.command == "spring":
            print(f"Time period T = {spring_period(args.mass, args.k):.4f} s")
        elif args.command == "pendulum":
            print(f"Time period T = {pendulum_period(args.length):.4f} s")
        elif args.command == "frequency":
            print(f"Frequency f = {frequency_from_period(args.period):.4f} Hz")
        elif args.command == "wave":
            print(f"Wave speed v = {wave_speed(args.frequency, args.wavelength):.4f} m/s")
        elif args.command == "sound":
            print(f"Speed of sound v = {sound_speed_in_air(args.celsius):.2f} m/s")
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
