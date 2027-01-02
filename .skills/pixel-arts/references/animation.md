# Animation

Save one .sprite file per frame (walk_1.sprite, walk_2.sprite), same canvas and
palette.

- Idle (2-4 frames, ~300 ms each): move head and torso 1px, keep feet still.
- Walk (4 frames, ~150 ms each): contact, passing, contact (other leg), passing.
  Body rises 1px on passing frames.
- Attack (3-5 frames): wind-up held longer, fast strike, short recovery.

Preview as a looping GIF before delivering:

```python
from PIL import Image
frames = [Image.open(f"walk_{i}_8x.png").convert("RGBA") for i in range(1, 5)]
frames[0].save("walk.gif", save_all=True, append_images=frames[1:],
               duration=150, loop=0, disposal=2)
```
