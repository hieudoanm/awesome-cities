import { PiArrowRight, PiCity, PiDownloadSimple } from 'react-icons/pi';
import { CitySkylineVisual } from '@/components/CitySkylineVisual';
import { GITHUB, MACOS_ZIP } from '@/lib/links';
import Reveal from './Reveal';

const STATS: Array<[string, string]> = [
  ['195', 'capital skylines'],
  ['0', 'network access'],
  ['100%', 'pixel-exact'],
];

export const Hero = () => (
  <Reveal mode="animate" duration={0.55} y={24}>
    <section className="overflow-hidden pt-16 pb-16 md:pt-24">
      <div className="mx-auto grid w-full max-w-6xl items-center gap-12 px-5 lg:grid-cols-[1.05fr_0.95fr]">
        <div>
          <div className="badge border-primary/40 bg-primary/10 text-primary mb-5 gap-2 px-4 py-3">
            <PiCity className="h-4 w-4" />
            Native Swift · macOS menu bar
          </div>
          <h1 className="m-0 max-w-2xl text-4xl leading-[1.05] font-bold tracking-tight text-balance md:text-6xl">
            Pixel-art skylines, living in your menu bar.
          </h1>
          <p className="text-base-content/60 mt-6 max-w-xl text-xl leading-8">
            Open Pixel Bar puts a crisp pixel-art city skyline next to your
            clock — every world capital, rendered nearest-neighbor at exact
            pixels. Native, offline, no accounts. The artwork is the app.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <a href={MACOS_ZIP} className="btn btn-primary btn-lg">
              <PiDownloadSimple className="h-5 w-5" />
              Download for macOS
            </a>
            <a
              href={GITHUB}
              target="_blank"
              rel="noreferrer"
              className="btn btn-ghost btn-lg">
              View source
              <PiArrowRight className="h-4 w-4" />
            </a>
          </div>
          <dl className="mt-10 grid grid-cols-3 gap-5">
            {STATS.map(([value, label]) => (
              <div key={label}>
                <dt className="text-2xl font-bold tabular-nums">{value}</dt>
                <dd className="text-base-content/60 m-0 text-sm">{label}</dd>
              </div>
            ))}
          </dl>
        </div>
        <CitySkylineVisual />
      </div>
    </section>
  </Reveal>
);
