import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { CityExplorer } from '../CityExplorer';
import citiesJson from '@/data/cities.json';

describe('CityExplorer', () => {
  it('renders every city in the corpus initially', () => {
    render(<CityExplorer />);
    expect(
      screen.getByText(`${citiesJson.length} of ${citiesJson.length} cities`)
    ).toBeTruthy();
  });

  it('streams each scene from raw.githubusercontent.com with exact pixels', () => {
    render(<CityExplorer />);
    const images = document.querySelectorAll('img');
    expect(images.length).toBe(citiesJson.length);
    const first = images[0] as HTMLImageElement;
    expect(first.src).toContain('raw.githubusercontent.com');
    expect(first.className).toContain('[image-rendering:pixelated]');
  });

  it('filters by city name as you type', () => {
    render(<CityExplorer />);
    fireEvent.change(screen.getByLabelText('search cities'), {
      target: { value: 'hanoi' },
    });
    expect(screen.getByText('1 of 512 cities')).toBeTruthy();
    expect(screen.getByText('hanoi')).toBeTruthy();
  });

  it('filters by country and region as well', () => {
    render(<CityExplorer />);
    const input = screen.getByLabelText('search cities');
    fireEvent.change(input, { target: { value: 'vietnam' } });
    const count = screen.getByText(/of 512 cities/).textContent;
    expect(Number(count?.split(' ')[0])).toBeGreaterThan(3);
    fireEvent.change(input, { target: { value: 'southeast asia' } });
    const regional = screen.getByText(/of 512 cities/).textContent;
    expect(Number(regional?.split(' ')[0])).toBeGreaterThan(10);
  });

  it('shows the empty state when nothing matches', () => {
    render(<CityExplorer />);
    fireEvent.change(screen.getByLabelText('search cities'), {
      target: { value: 'not-a-real-city-xyz' },
    });
    expect(screen.getByText('0 of 512 cities')).toBeTruthy();
  });

  it('filters by continent chips and resets with all', () => {
    render(<CityExplorer />);
    fireEvent.click(screen.getByRole('button', { name: 'europe' }));
    const europeCount = citiesJson.filter(
      (c) => c.continent === 'europe'
    ).length;
    expect(screen.getByText(`${europeCount} of 512 cities`)).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'all' }));
    expect(screen.getByText('512 of 512 cities')).toBeTruthy();
  });

  it('combines continent filter with the search query', () => {
    render(<CityExplorer />);
    fireEvent.click(screen.getByRole('button', { name: 'asia' }));
    fireEvent.change(screen.getByLabelText('search cities'), {
      target: { value: 'hanoi' },
    });
    expect(screen.getByText('1 of 512 cities')).toBeTruthy();
  });
});
