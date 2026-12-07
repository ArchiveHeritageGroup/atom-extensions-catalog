/** Replace {0}, {1} ... in a localized string. */
export function format(template: string, ...args: Array<string | number>): string {
  return template.replace(/\{(\d+)\}/g, (m: string, i: string) => (args[Number(i)] !== undefined ? String(args[Number(i)]) : m));
}

/** A strict positive whole number from text; blank is undefined; anything else is null (invalid). */
export function parseId(text: string): number | undefined | null {
  const t = text.trim();
  if (t === '') {
    return undefined;
  }
  return /^[1-9]\d{0,9}$/.test(t) ? Number(t) : null;
}
