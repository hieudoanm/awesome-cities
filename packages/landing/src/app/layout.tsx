import type { Metadata } from 'next';
import './globals.css';

const DESCRIPTION =
  'A native macOS menu-bar app that puts crisp pixel-art city skylines next to your clock — 195 world capitals rendered nearest-neighbor at exact pixels, generated deterministically in code. Free, open source, fully offline, no accounts, no telemetry.';

const JSON_LD = {
  '@context': 'https://schema.org',
  '@graph': [
    {
      '@type': 'WebSite',
      name: 'open.pixel.bar',
      url: 'https://hieudoanm.github.io/open.pixel.bar/',
      description: DESCRIPTION,
    },
    {
      '@type': 'SoftwareApplication',
      name: 'Open Pixel Bar',
      applicationCategory: 'LifestyleApplication',
      operatingSystem: 'macOS',
      description: DESCRIPTION,
      url: 'https://hieudoanm.github.io/open.pixel.bar/',
      offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
    },
  ],
};

export const metadata: Metadata = {
  metadataBase: new URL('https://hieudoanm.github.io/open.pixel.bar/'),
  title: 'Open Pixel Bar — pixel-art skylines in your menu bar',
  description: DESCRIPTION,
  keywords: [
    'pixel-art',
    'menu-bar',
    'macos',
    'skyline',
    'cities',
    'pixelated',
    'swift',
    'macos',
    'local-first',
    'hieudoanm',
  ],
  openGraph: {
    title: 'Open Pixel Bar — pixel-art skylines in your menu bar',
    description: DESCRIPTION,
    url: 'https://hieudoanm.github.io/open.pixel.bar/',
    images: ['/og.png'],
  },
  twitter: { card: 'summary_large_image', images: ['/og.png'] },
};

// Applies the stored/system theme before first paint so there is no flash.
const themeScript = `(() => {
  try {
    const stored = localStorage.getItem('theme');
    const dark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    document.documentElement.dataset.theme = stored || (dark ? 'open-pixel-bar-dark' : 'open-pixel-bar-light');
  } catch {
    document.documentElement.dataset.theme = 'open-pixel-bar-light';
  }
})();`;

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" data-theme="open-pixel-bar-light">
      <head>
        <script dangerouslySetInnerHTML={{ __html: themeScript }} />
      </head>
      <body className="bg-base-100 text-base-content min-h-screen antialiased">
        {children}
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(JSON_LD) }}
        />
      </body>
    </html>
  );
}
