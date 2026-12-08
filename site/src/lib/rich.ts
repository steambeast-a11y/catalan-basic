/** Tiny inline markup for content strings: {{ca|text}} -> Catalan span, **text** -> strong. Input is escaped first. */
export function rich(s: string): string {
  const esc = s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  return esc
    .replace(/\{\{ca\|(.+?)\}\}/g, '<span lang="ca">$1</span>')
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
}
