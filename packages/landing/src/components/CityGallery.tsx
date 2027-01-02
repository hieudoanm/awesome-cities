import Link from 'next/link';

// The corpus demo: real generated scenes streamed straight from the
// repository — raw.githubusercontent.com URLs into packages/assets/arts,
// so the gallery is always the current corpus with no copy step. Transparent
// silhouettes sit on a deep-navy card so the pixel work reads exactly as it
// does composited in the app.
const RAW =
  'https://raw.githubusercontent.com/hieudoanm/awesome-cities/master/packages/assets/arts/sprites/cities';

const CITIES: Array<{ name: string; path: string; note: string }> = [
  {
    name: 'london',
    path: 'europe/northern-europe/united-kingdom/london',
    note: 'eye · big ben · tower bridge · wembley',
  },
  {
    name: 'new york',
    path: 'north-america/northern-america/united-states/new-york-city',
    note: 'statue of liberty · empire state',
  },
  {
    name: 'chicago',
    path: 'north-america/northern-america/united-states/chicago',
    note: 'willis tower · skyline corkscrews',
  },
  {
    name: 'ho chi minh city',
    path: 'asia/southeast-asia/vietnam/ho-chi-minh-city',
    note: 'bitexco helipad · ben thanh · landmark 81',
  },
  {
    name: 'hanoi',
    path: 'asia/southeast-asia/vietnam/hanoi',
    note: 'temple of literature · mausoleum',
  },
  {
    name: 'toronto',
    path: 'north-america/northern-america/canada/toronto',
    note: 'cn tower · rom crystal',
  },
  {
    name: 'paris',
    path: 'europe/western-europe/france/paris',
    note: 'eiffel · arc de triomphe',
  },
  {
    name: 'tokyo',
    path: 'asia/east-asia/japan/tokyo',
    note: 'skytree · pagoda',
  },
  {
    name: 'cairo',
    path: 'africa/northern-africa/egypt/cairo',
    note: 'pyramids · citadel',
  },
  {
    name: 'sydney',
    path: 'oceania/australia-and-new-zealand/australia/sydney',
    note: 'opera house · harbour bridge',
  },
  {
    name: 'rio de janeiro',
    path: 'south-america/south-america/brazil/rio-de-janeiro',
    note: 'christ the redeemer',
  },
  {
    name: 'new delhi',
    path: 'asia/southern-asia/india/new-delhi',
    note: 'india gate · lotus temple',
  },
  {
    name: 'hue',
    path: 'asia/southeast-asia/vietnam/hue',
    note: 'thien mu · citadel · phu cam spires',
  },
  {
    name: 'can tho',
    path: 'asia/southeast-asia/vietnam/can-tho',
    note: 'ong pagoda · cable-stayed bridge',
  },
  {
    name: 'hai phong',
    path: 'asia/southeast-asia/vietnam/hai-phong',
    note: 'opera house · du hang pagoda',
  },
];

export const CityGallery = () => (
  <section className="px-5 py-16" id="cities">
    <div className="mx-auto w-full max-w-6xl">
      <div className="mb-10 text-center">
        <span className="badge bg-primary/10 text-primary mb-4 border-0 px-4 py-3 font-mono text-xs tracking-widest">
          the corpus, live
        </span>
        <h2 className="m-0 text-3xl font-bold tracking-tight md:text-4xl">
          512 city skylines — these stream from the repo itself
        </h2>
        <p className="text-base-content/60 mx-auto mt-4 max-w-2xl">
          Every card below loads its scene straight from{' '}
          <code className="text-primary font-mono text-sm">
            raw.githubusercontent.com
          </code>{' '}
          — no copies, no sync step. What you see is the current corpus, byte
          for byte what the app renders.
        </p>
      </div>
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-3">
        {CITIES.map((city) => (
          <figure
            key={city.path}
            className="card border-base-300 m-0 overflow-hidden border bg-[#20222a]">
            <div className="flex h-28 items-end justify-center overflow-hidden px-3">
              {/* eslint-disable-next-line @next/next/no-img-element -- pixel art must stay unresampled; next/image optimization would destroy exact pixels */}
              <img
                src={`${RAW}/${city.path}.png`}
                alt={`${city.name} pixel-art skyline`}
                className="h-full w-auto [image-rendering:pixelated]"
                width={180}
                height={60}
                loading="lazy"
              />
            </div>
            <figcaption className="border-base-300/60 flex items-center justify-between border-t px-4 py-2.5">
              <span className="font-mono text-xs font-semibold tracking-widest text-white/90">
                {city.name}
              </span>
              <span className="font-mono text-[10px] text-white/40">
                {city.note}
              </span>
            </figcaption>
          </figure>
        ))}
      </div>
      <p className="text-base-content/40 mt-8 text-center font-mono text-xs">
        transparent silhouettes · 180×60 · alpha 0 or 255, never in between
      </p>
      <div className="mt-6 text-center">
        <Link href="/explore" className="btn btn-neutral rounded-full">
          browse all 512 cities →
        </Link>
      </div>
    </div>
  </section>
);
