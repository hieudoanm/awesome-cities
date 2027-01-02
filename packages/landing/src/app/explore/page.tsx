import type { Metadata, NextPage } from 'next';
import Link from 'next/link';
import { PiArrowLeft } from 'react-icons/pi';

import { CityExplorer } from '@/components/CityExplorer';

export const metadata: Metadata = {
  title: 'explore — all 512 city skylines',
  description:
    'Search and filter all 512 deterministic pixel-art city skylines, streamed live from the awesome-cities corpus.',
};

const Explore: NextPage = () => (
  <main>
    <div className="mx-auto max-w-6xl px-6 pt-8">
      <Link href="/" className="btn btn-ghost btn-sm rounded-full font-mono">
        <PiArrowLeft className="h-4 w-4" /> back
      </Link>
      <div className="pt-10 text-center">
        <span className="badge badge-neutral badge-sm font-mono tracking-widest uppercase">
          the directory
        </span>
        <h1 className="mt-4 text-3xl font-bold tracking-tight text-balance sm:text-4xl">
          all 512 cities — search the corpus
        </h1>
        <p className="text-base-content/60 mx-auto mt-4 max-w-2xl">
          Every skyline in the collection, streamed live from the repository.
          Filter by continent or type a city, country or region.
        </p>
      </div>
    </div>
    <CityExplorer />
  </main>
);

export default Explore;
