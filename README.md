# Saltwind Circuit

A 3D car racing game that runs in the browser. Race a friend on another network, or play alone against computer rivals.

**Play it: https://coffee-n-commits.github.io/saltwind-circuit/**

![The tracks](pictures/tracks.jpg)

## Play with a friend

1. Both of you open the link above.
2. Pick a map, choose "Play with a friend" and create a room.
3. Send your friend the 5-letter room code. Their game switches to your map when they join.

You both need the same version of the game.

## Controls

| Key | Action |
|---|---|
| W A S D or arrows | Drive |
| Space while steering | Drift, then let go for a boost |
| F | Nitro |
| Q | Spin |
| C | Change camera |
| B | Look back |
| R | Reset the car |
| M | Music on or off |

You can change the keys in Settings. Keep Steering help on for easy control: the car follows the road, slows for sharp bends and stays off the walls.

Pick a map, then a car, then race. To play together, one of you creates a room and the other presses Join a friend and types the code.

![The menu: map, car and race](pictures/menu.jpg)

![Crash, drift and brake effects](pictures/effects.jpg)

Water, mud, sand, snow, hay bales and crates on the road slow you down but never knock you out.

Cars crash only at high speed: a hard hit on the side boundary wrecks your car, and a hard hit between two cars wrecks both.

![Crashes, water, hay and snow](pictures/obstacles.jpg)

## Tracks

Saltwind Coast, Neon Harbour, Singapore Bay, Rajputana Streets, Fuji Touge, Alpine Pass, Desert Mirage, Red Rock Canyon and Palm Cove. They have bridges, rivers, tunnels, ramps, swinging barrels, rolling hay bales, flooded roads and things to smash.

## Change the game

Edit `source/game.html`, then run:

```
python source/build.py
```

This puts the code, cars and models together into `index.html`. You need Python 3 and nothing else. The game loads three.js and PeerJS from the internet, so you need a connection to play.

## Credits

- Strale V12 is based on [Car Concept](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CarConcept) by Khronos Group and Unity Fan, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), changed for this game.
- Obstacles, the shipwreck and the ground photos are from [Poly Haven](https://polyhaven.com) (CC0).
- 3D graphics use [three.js](https://threejs.org). Online play uses [PeerJS](https://peerjs.com).
