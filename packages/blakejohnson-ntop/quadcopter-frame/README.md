# Quadcopter Frame

**Built with AI assistance (Claude Opus 5.5).**

A flat-plate multirotor frame: a central hub, arms on a polar pattern, and a motor mount at the end of each arm.

![Quadcopter Frame](cover.gif)

## About

A flat-plate multirotor frame: a central hub, arms on a polar pattern, and a motor mount at the end of each arm.

One arm is built once — a beam out to the motor axis, a pad at the end, four mounting holes and a clearance hole under the motor bell — and then repeated about the frame axis. Arm Count changes the aircraft from a tricopter to a hexacopter without touching anything else.

The motor pad is sized from the mounting bolt square, so the pad follows the motor rather than being set on its own. The stack holes sit on their own square, turned to fall between the arms.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Arm Count | real | Number of arms, and so of motors. Three makes a tricopter, four a quadcopter, six a hexacopter. Min: 2 / Default: 4 / Max: 13 |
| Motor Spacing | real | Distance from one motor axis to the one opposite. This is the number a propeller size is usually quoted against. Min: 100 mm / Default: 250 mm / Max: 1200 mm |
| Arm Width | real | Width of each arm beam. Min: 3 mm / Default: 16 mm / Max: 54 mm |
| Plate Thickness | real | Thickness of the plate the whole frame is cut from. The lower limit is twice Edge Round, below which the rounded edges meet in the middle. Min: 2 mm / Default: 5 mm / Max: 20 mm |
| Hub Radius | real | Radius of the central plate the arms run out from. Min: 24 mm / Default: 35 mm / Max: 110 mm |
| Motor Bolt Spacing | real | Side of the square the four motor bolts sit on. 16 mm and 19 mm are the common patterns. Min: 7 mm / Default: 16 mm / Max: 120 mm |
| Motor Bolt Diameter | real | Diameter of each motor mounting hole. 3.2 mm clears an M3 bolt. Min: 1 mm / Default: 3.2 mm / Max: 7.9 mm |
| Stack Hole Spacing | real | Side of the square the flight stack bolts to. 30.5 mm is the common pattern, 20 mm the small one. Min: 5 mm / Default: 30.5 mm / Max: 46 mm |
| Stack Hole Diameter | real | Diameter of each stack mounting hole. Min: 0.5 mm / Default: 3.3 mm / Max: 26 mm |

## Use

1. Download `quadcopter-frame.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
