import { fireEvent, render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it } from 'vitest';
import { ThemeToggle } from '../ThemeToggle';

describe('ThemeToggle', () => {
  beforeEach(() => {
    document.documentElement.removeAttribute('data-theme');
    localStorage.clear();
  });

  it('switches from dark to light and persists the choice', () => {
    document.documentElement.dataset.theme = 'awesome-cities-dark';
    render(<ThemeToggle />);
    fireEvent.click(screen.getByRole('button', { name: /toggle theme/i }));
    expect(document.documentElement.dataset.theme).toBe('awesome-cities-light');
    expect(localStorage.getItem('theme')).toBe('awesome-cities-light');
  });

  it('switches back to dark', () => {
    document.documentElement.dataset.theme = 'awesome-cities-light';
    render(<ThemeToggle />);
    fireEvent.click(screen.getByRole('button', { name: /toggle theme/i }));
    expect(document.documentElement.dataset.theme).toBe('awesome-cities-dark');
  });
});
