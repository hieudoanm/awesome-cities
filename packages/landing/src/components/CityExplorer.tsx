'use client';

// The full-corpus explorer: every one of the 512 city scenes, searchable and
// filterable client-side. The index is generated from the real scene tree by
// packages/assets/arts/scripts/export_landing_index.py — paths can never
// drift from the corpus. Scenes stream straight from raw.githubusercontent.com.
import { useMemo, useState } from 'react';
import { PiMagnifyingGlass } from 'react-icons/pi';

import citiesJson from '@/data/cities.json';

const RAW =
  'https://raw.githubusercontent.com/hieudoanm/awesome-cities/master/packages/assets/arts/sprites/cities';

interface CityRecord {
  name: string;
  slug: string;
  path: string;
  continent: string;
  region: string;
  country: string;
}

const CITIES = citiesJson as CityRecord[];

const CONTINENTS = Array.from(new Set(CITIES.map((c) => c.continent))).sort();

export const CityExplorer = () => {
  const [query, setQuery] = useState('');
  const [continent, setContinent] = useState<string>('all');

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return CITIES.filter((city) => {
      if (continent !== 'all' && city.continent !== continent) return false;
      if (!q) return true;
      return (
        city.name.toLowerCase().includes(q) ||
        city.country.includes(q) ||
        city.region.includes(q)
      );
    });
  }, [query, continent]);

  return (
    <section className="px-6 py-16">
      <div className="mx-auto max-w-6xl">
        <div className="flex flex-col items-center gap-4">
          <label className="input input-bordered flex w-full max-w-md items-center gap-2 rounded-full">
            <PiMagnifyingGlass className="text-base-content/40 h-4 w-4" />
            <input
              type="search"
              placeholder="search 512 cities…"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              className="grow"
              aria-label="search cities"
            />
          </label>
          <div className="flex flex-wrap justify-center gap-2">
            {['all', ...CONTINENTS].map((c) => (
              <button
                key={c}
                type="button"
                onClick={() => setContinent(c)}
                className={`btn btn-sm rounded-full font-mono tracking-wider ${
                  continent === c ? 'btn-neutral' : 'btn-ghost'
                }`}>
                {c}
              </button>
            ))}
          </div>
          <p className="text-base-content/40 font-mono text-xs">
            {filtered.length} of {CITIES.length} cities
          </p>
        </div>

        <div className="mt-8 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
          {filtered.map((city) => (
            <figure
              key={city.path}
              className="card border-base-300 m-0 overflow-hidden border bg-[#20222a]">
              <div className="flex h-20 items-end justify-center overflow-hidden px-2">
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
              <figcaption className="border-base-300/60 flex items-center justify-between gap-2 border-t px-3 py-2">
                <span className="truncate font-mono text-xs font-semibold tracking-wider text-white/90">
                  {city.name.toLowerCase()}
                </span>
                <span className="shrink-0 font-mono text-[10px] text-white/40">
                  {city.country}
                </span>
              </figcaption>
            </figure>
          ))}
        </div>
      </div>
    </section>
  );
};
