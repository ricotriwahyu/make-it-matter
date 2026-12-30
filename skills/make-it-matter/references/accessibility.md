# Accessibility review

Start at the task entry, not a component in isolation. Contents: floors, names and structure, keyboard, status, vision and touch, measuring snippet, report.

## Floors

| Check | Minimum |
|---|---|
| Body text contrast | 4.5:1 (7:1 for AAA) |
| Large text, meaningful icons, control boundaries, focus | 3:1 |
| Touch target | 44pt iOS, 48dp Android; on the web 24 by 24 CSS px or enough spacing, and 44 for primary actions; the hit area may be larger than the visible mark |
| Reflow | No loss or two-way scrolling at 320 CSS px wide |
| Text size | Usable at 200% zoom and at the largest system size |
| Flashing | No more than three flashes a second |

## Names and structure

- Use the platform's native element: a link navigates, a button acts. ARIA is for what native elements cannot say, and it adds no behaviour.
- Every control has a name matching its visible label. Icon-only controls need one. Fields keep a persistent visible label tied to the input; a placeholder is not a label.
- Alt text gives the information the image adds. Decoration has `alt=""` or is hidden, and never repeats adjacent text.
- One H1, headings in order, landmarks, a skip link before long navigation, `lang` on the page. Tables have header cells.

## Keyboard

- Go forward and back with Tab; operate with Enter, Space and arrows where the pattern expects them; close with Escape.
- Focus is visible on every stop, against its actual background, and not hidden by sticky bars. Order matches reading.
- A modal contains focus, makes the rest inert and returns focus to the opener. If the opener is gone, go to a sensible neighbour. Never trap focus in the page itself.
- Every drag, swipe or long press has a single-pointer or button alternative.

## Status and time

- Put failures and recovery in text next to the field, associated with it. Keep what was typed.
- Announce an asynchronous result once in a polite live region; use an alert for urgent errors only. Do not steal focus on each keystroke.
- Warn before a timeout and let people extend it. Let people pause, stop or hide anything that starts by itself and moves for more than five seconds.

## Vision, touch and sound

- State never depends on colour, position, sound or motion alone. Check greyscale and high-contrast mode.
- Reduced motion keeps feedback and removes travel, parallax and large zoom.
- Provide captions, and in games a visual or tactile alternative to critical sound, remappable controls, hold or toggle, subtitle size, and separate shake and flash switches.

## Measuring snippet

If you are allowed to run code in the page, evaluate this in the console or through the browser tool after animations end. It only reads. Hits are leads: inline links and spaced targets can be exempt, and it cannot judge names, order or contrast over images.

```js
(() => {
  const seen = e => e.checkVisibility?.() !== false && e.getClientRects().length > 0;
  const tag = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + ' ' + (e.textContent || '').trim().slice(0, 30);
  const byId = e => (e.getAttribute('aria-labelledby') || '').split(/\s+/).map(id => id && document.getElementById(id)?.textContent || '').join(' ').trim();
  const name = e => [e.getAttribute('aria-label'), byId(e), e.labels?.[0]?.textContent,
    /^(SELECT|TEXTAREA)$/.test(e.tagName) ? '' : e.textContent, e.title, e.querySelector('img[alt]')?.alt,
    /^(submit|button|reset)$/.test(e.type) ? e.value : ''].map(t => (t || '').trim()).find(Boolean) || '';
  const controls = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[tabindex="0"]')].filter(seen);
  const wide = document.documentElement.clientWidth;
  return {
    overflow: document.documentElement.scrollWidth - wide,
    unnamed: controls.filter(e => !name(e)).map(tag),
    small: controls.filter(e => { const r = e.getBoundingClientRect(); return r.width < 24 || r.height < 24; }).map(tag),
    clipped: [...document.querySelectorAll('body *')].filter(e => seen(e) && e.children.length === 0 &&
      e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX !== 'visible').map(tag),
    noAlt: [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.src.slice(-40)),
    headings: [...document.querySelectorAll('h1,h2,h3,h4')].filter(seen).map(tag)
  };
})()
```

Compute contrast from the foreground and the solid background actually behind it, or use the browser's accessibility panel.

## Report

Name the task and input method, the exact barrier, who is affected, the correction and the retest. Distinguish source inspection, tool output, keyboard testing and a real screen-reader run. Never infer compliance from one tool or from code alone.
