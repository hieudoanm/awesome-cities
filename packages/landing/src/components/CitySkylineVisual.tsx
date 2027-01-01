import { BASE } from '@/lib/paths';

// The hero visual is the product itself: real generated pixel-art skylines
// from packages/assets/arts, scaled with nearest-neighbor interpolation —
// the same rendering discipline the menu-bar app enforces.
const SCENES: Array<{ src: string; city: string; rotate: string }> = [
  { src: '/scenes/london.png', city: 'london · europe', rotate: 'rotate-1' },
  {
    src: '/scenes/new-york.png',
    city: 'new york · n. america',
    rotate: '-rotate-1',
  },
  {
    src: '/scenes/rio-de-janeiro.png',
    city: 'rio · s. america',
    rotate: 'rotate-2',
  },
  { src: '/scenes/tokyo.png', city: 'tokyo · asia', rotate: '-rotate-2' },
  { src: '/scenes/cairo.png', city: 'cairo · africa', rotate: 'rotate-1' },
  { src: '/scenes/sydney.png', city: 'sydney · oceania', rotate: '-rotate-1' },
];

export const CitySkylineVisual = () => (
  <div className="relative mx-auto grid w-full max-w-xl grid-cols-2 gap-4">
    {SCENES.map((scene) => (
      <div
        key={scene.city}
        className={`card border-base-300 bg-base-100 border ${scene.rotate}`}>
        <div className="card-body p-2.5">
          {/* eslint-disable-next-line @next/next/no-img-element -- pixel art must stay unresampled; next/image optimization would destroy exact pixels */}
          <img
            src={`${BASE}${scene.src}`}
            alt={`${scene.city} skyline in pixel art`}
            className="w-full [image-rendering:pixelated]"
            width={180}
            height={60}
          />
          <div className="flex items-center justify-between pt-1">
            <span className="text-primary font-mono text-xs font-semibold tracking-widest">
              {scene.city}
            </span>
          </div>
        </div>
      </div>
    ))}
    <div className="col-span-2 text-center">
      <span className="text-base-content/40 font-mono text-xs">
        six continents · 180×60 exact pixels — blurry is a defect
      </span>
    </div>
  </div>
);
