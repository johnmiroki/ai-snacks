(() => {
  const byId = id => document.getElementById(id);
  // Use an ordinary file URL online. Saved copies retain the embedded ZIP.
  const embedded = document.querySelector('a.primary[download]');
  if (embedded && /^https?:$/.test(location.protocol)) {
    const direct = byId('direct');
    const data = embedded.href;
    embedded.href = direct.href;
    direct.href = data;
    direct.download = embedded.download;
    direct.textContent = 'Offline ZIP fallback';
  }
  const rows = [...document.querySelectorAll('tbody tr')];
  const controls = rows.map(row => [...row.querySelectorAll('input,select')]);
  const names = ['Claude Code', 'Codex CLI'];
  const output = byId('result');

  function compare() {
    if (controls.flat().some(el => !el.validity.valid)) return 'Check the numbers before saving.';
    const scores = controls[1].map(el => el.value);
    const decisions = controls[5].map(el => el.value);
    if (decisions.some((v, i) => v === 'Ready' && Number(scores[i]) !== 8))
      return 'A ready patch needs 8/8 checks. Review the scores or decisions.';
    if (decisions.includes('')) return 'Choose both review decisions to compare.';
    const ready = decisions.map(v => v === 'Ready');
    if (!ready.some(Boolean)) return 'Both patches need more work.';
    if (!ready.every(Boolean)) return names[ready.indexOf(true)] + ' produced the only patch you marked ready.';
    const effort = controls[4].map(el => el.value);
    if (effort.includes('')) return 'Both patches are ready. Add human effort to compare review time.';
    const gap = Number(effort[0]) - Number(effort[1]);
    if (gap === 0) return 'Both patches are ready and took equal human effort.';
    return 'Both patches are ready. ' + names[gap > 0 ? 1 : 0] + ' took ' +
      Math.abs(gap).toLocaleString('en', {maximumFractionDigits: 2}) + ' fewer minutes of human effort in this run.';
  }

  function update() {
    output.textContent = compare();
    byId('export').disabled = controls.flat().some(el => !el.validity.valid) ||
      controls[5].some((el, i) => el.value === 'Ready' && Number(controls[1][i].value) !== 8);
  }

  // Treat entries as literal text when the Markdown is rendered.
  const clean = value => value.replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/([\\|`*_\[\]])/g, '\\$1');

  function report() {
    const lines = ['# Claude Code vs Codex CLI', '', 'One billing exercise · ' +
      new Date().toISOString().slice(0, 10), '', '| Measure | Claude Code | Codex CLI |', '| --- | --- | --- |'];
    rows.forEach((row, i) => lines.push('| ' + row.cells[0].textContent + ' | ' +
      controls[i].map(field => clean(field.value) || '—').join(' | ') + ' |'));
    lines.push('', compare(), '', '## Review notes', '',
      byId('notes').value.split('\n').map(s => '> ' + clean(s)).join('\n'), '',
      'Single trial. Repeat on a representative task before choosing a default.', '',
      '[Run the same trial with AI Snacks](' + document.querySelector('link[rel=canonical]').href + ')', '');
    return lines.join('\n');
  }

  document.querySelectorAll('button[hidden]').forEach(btn => { btn.hidden = false; });
  byId('theme').addEventListener('click', () => {
    const root = document.documentElement;
    const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    root.dataset.theme = dark ? 'light' : 'dark';
  });
  document.querySelectorAll('[data-copy]').forEach(btn => {
    const original = btn.textContent;
    btn.addEventListener('click', async () => {
      const target = byId(btn.dataset.copy);
      try {
        await navigator.clipboard.writeText(target.textContent);
        btn.textContent = 'Copied';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(target);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        btn.textContent = 'Text selected · copy manually';
      }
      setTimeout(() => { btn.textContent = original; }, 3200);
    });
  });
  byId('export').addEventListener('click', () => {
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([report()], {type:'text/markdown;charset=utf-8'}));
    link.download = 'ai-snacks-trial-report.md';
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  });
  byId('scorecard').addEventListener('input', update);
  window.addEventListener('pageshow', update);
  update();
})();
