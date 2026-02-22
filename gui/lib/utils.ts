// Simple utility for merging class names
// This is a simplified version - for full functionality, install clsx and tailwind-merge
export function cn(...classes: (string | undefined | null | false)[]): string {
  return classes.filter(Boolean).join(' ');
}

