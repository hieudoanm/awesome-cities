import { renderToStaticMarkup } from 'react-dom/server';
import type { ReactElement } from 'react';
import { describe, expect, it, vi } from 'vitest';

vi.mock('next/navigation', () => ({
  useRouter: () => ({ push: vi.fn(), replace: vi.fn(), prefetch: vi.fn() }),
  usePathname: () => '/explore',
  useSearchParams: () => new URLSearchParams(),
  useParams: () => ({}),
}));

describe('explore/page.tsx', () => {
  it('renders without crashing', async () => {
    const mod = await import('../explore/page');
    const element = (await mod.default({})) as ReactElement;
    const html = renderToStaticMarkup(element);
    expect(html).toContain('all 512 cities');
  });

  it('exposes explorer metadata', async () => {
    const mod = await import('../explore/page');
    expect(mod.metadata?.title).toContain('512');
  });
});
