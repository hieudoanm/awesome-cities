import {
  PiAppleLogo,
  PiArrowRight,
  PiDownloadSimple,
  PiInfo,
} from 'react-icons/pi';
import { MACOS_DMG, RELEASES } from '@/lib/links';
import Reveal from './Reveal';

export const Download = () => (
  <Reveal duration={0.5}>
    <section id="download" className="bg-base-200 py-20">
      <div className="mx-auto max-w-6xl px-5">
        <div className="mx-auto mb-10 max-w-2xl text-center">
          <h2 className="m-0 text-3xl font-bold tracking-tight text-balance md:text-4xl">
            Download Awesome Cities
          </h2>
          <p className="text-base-content/60 mt-4 text-lg leading-8">
            macOS only — the menu bar is the platform. Early builds are
            unsigned: on first launch, right-click → Open once.
          </p>
        </div>
        <div className="mx-auto grid max-w-3xl gap-5 md:grid-cols-2">
          <article className="card border-primary/30 bg-base-100 border">
            <div className="card-body p-7">
              <PiAppleLogo className="h-7 w-7" />
              <h3 className="m-0 text-xl font-semibold">macOS</h3>
              <p className="text-base-content/60 m-0 text-sm">
                macOS 13 or newer, Apple Silicon and Intel. Open the dmg, drag
                to Applications, and a skyline appears next to your clock.
              </p>
              <a href={MACOS_DMG} className="btn btn-primary mt-4">
                <PiDownloadSimple className="h-5 w-5" />
                Download dmg
              </a>
            </div>
          </article>
          <article className="card border-base-300 bg-base-100 border">
            <div className="card-body p-7">
              <PiInfo className="h-7 w-7" />
              <h3 className="m-0 text-xl font-semibold">Honest status</h3>
              <p className="text-base-content/60 m-0 text-sm">
                Awesome Cities is early: the asset pipeline is done and tested,
                the native shell is being built. Releases land on GitHub as they
                ship — no waitlist, no newsletter.
              </p>
              <a
                href={RELEASES}
                target="_blank"
                rel="noreferrer"
                className="btn btn-neutral mt-4">
                Watch releases
                <PiArrowRight className="h-4 w-4" />
              </a>
            </div>
          </article>
        </div>
      </div>
    </section>
  </Reveal>
);
