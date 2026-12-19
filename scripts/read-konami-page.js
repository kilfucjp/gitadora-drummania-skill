// Pass this function to the browser's read-only DOM evaluator on each official page.
() => {
  const url = new URL(location.href);
  if (url.hostname !== 'p.eagate.573.jp') throw new Error('Expected KONAMI');
  if (url.pathname.endsWith('/profile.html')) {
    const table = [...document.querySelectorAll('table')].find(
      table => [...table.querySelectorAll('th')].some(cell => cell.innerText.trim() === 'DM')
        && [...table.rows].some(row => row.cells[0]?.innerText.trim() === '全曲Skill')
    );
    if (!table) throw new Error('DrumMania profile unavailable. Check sign-in.');
    return Object.fromEntries([...table.rows].filter(row => row.cells[0]?.tagName === 'TD')
      .map(row => [row.cells[0].innerText.trim(), row.cells[2].innerText.trim()]));
  }
  if (!url.pathname.endsWith('/skill.html') || url.searchParams.get('gtype') !== 'dm') {
    throw new Error('Expected DrumMania Skill page');
  }
  const category = document.querySelector('.hot.select_true, .other.select_true');
  if (!category) throw new Error('Active category unavailable');
  const rows = [...document.querySelectorAll('td.music_cell')].map(cell => {
    const [skill, rate, level] = [...cell.parentElement.cells].slice(1).map(item => item.innerText.trim());
    return {
      title: cell.querySelector('a').innerText.trim(),
      chart: [...cell.querySelector('[class*="diff_"]').classList].find(name => name.startsWith('diff_')).slice(5),
      skill: skill.replace(/\s*pts$/, ''),
      rate: rate.replace(/%$/, ''),
      level,
      cover: cell.querySelector('img.jacket').src
    };
  });
  return {category: category.classList.contains('hot') ? 'HOT' : 'OTHER', rows};
}
