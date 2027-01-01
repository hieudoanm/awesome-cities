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
];

export const CitySkylineVisual = () => (
  <div className="relative mx-auto flex w-full max-w-lg flex-col gap-5">
    {SCENES.map((scene, i) => (
      <div
        key={scene.city}
        className={`card border-base-300 bg-base-100 border ${scene.rotate}`}
        style={{ marginLeft: `${i * 8}%`, marginRight: `${(2 - i) * 8}%` }}>
        <div className="card-body p-3">
          {/* eslint-disable-next-line @next/next/no-img-element -- pixel art must stay unresampled; next/image optimization would destroy exact pixels */}
          <img
            src={scene.src}
            alt={`${scene.city} skyline in pixel art`}
            className="w-full [image-rendering:pixelated]"
            width={180}
            height={60}
          />
          <div className="flex items-center justify-between pt-1">
            <span className="text-primary font-mono text-xs font-semibold tracking-widest">
              {scene.city}
            </span>
            <span className="text-base-content/40 font-mono text-xs">
              180×60 · exact pixels
            </span>
          </div>
        </div>
      </div>
    ))}
    <div className="text-center">
      <span className="text-base-content/40 font-mono text-xs">
        rendered nearest-neighbor — blurry is a defect
      </span>
    </div>
  </div>
);
