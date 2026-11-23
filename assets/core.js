(function (root) {
  'use strict';
  const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const normalize = value => String(value ?? '').normalize('NFKC').toLocaleLowerCase().trim();
  const matches = (row, query) => normalize(JSON.stringify(row)).includes(normalize(query));
  function csv(rows, fields) {
    const cell = value => {
      let s = Array.isArray(value) ? value.join(' | ') : String(value ?? '');
      if (typeof value !== 'number' && (/^[\s\u0000-\u001f]*[=+@-]/.test(s) || /^[\t\r\n]/.test(s))) s = "'" + s;
      return '"' + s.replace(/"/g, '""') + '"';
    };
    return '\uFEFF' + [fields, ...rows.map(r => fields.map(f => r[f]))].map(r => r.map(cell).join(',')).join('\r\n');
  }
  function safeUrl(value) {
    try { const u = new URL(value); return ['https:', 'http:'].includes(u.protocol) ? u.href : ''; } catch { return ''; }
  }
  function pendulum(length, amplitude, damping, duration = 15) {
    if (![length, amplitude, damping, duration].every(Number.isFinite) || length <= 0 || amplitude < 0 || damping < 0 || duration <= 0) throw new Error('模型參數無效');
    const g = 9.80665, omega0 = Math.sqrt(g / length);
    if (damping >= omega0) throw new Error('此示範限欠阻尼條件');
    const omega = Math.sqrt(omega0 * omega0 - damping * damping);
    const points = Array.from({length: 301}, (_, i) => {
      const t = i * duration / 300;
      const angle = amplitude * Math.exp(-damping * t) * (Math.cos(omega * t) + damping / omega * Math.sin(omega * t));
      return {time_s: Number(t.toFixed(3)), angle_deg: Number(angle.toFixed(6))};
    });
    return {g, omega0, omega, period: 2 * Math.PI / omega, idealPeriod: 2 * Math.PI / omega0, points};
  }
  function validateNotes(value, disciplines, institutions) {
    if (!value || value.schemaVersion !== 1 || !Array.isArray(value.notes) || value.notes.length > 5000) throw new Error('備份格式不符，需 schemaVersion: 1 與 notes 陣列。');
    const ids = new Set();
    return value.notes.map(n => {
      if (!n || typeof n !== 'object' || typeof n.id !== 'string' || !n.id.trim() || n.id.length > 200 || ids.has(n.id)) throw new Error('筆記 ID 缺漏或重複。');
      ids.add(n.id);
      const required = ['title','disciplineId','institutionId','question','model','method','evidence','limits','sourceUrl','status','updatedAt'];
      if (!required.every(k => typeof n[k] === 'string') || !n.title.trim()) throw new Error('筆記欄位缺漏。');
      if (!disciplines.some(d => d.id === n.disciplineId)) throw new Error('筆記含未知學門。');
      if (n.institutionId && !institutions.some(i => i.id === n.institutionId)) throw new Error('筆記含未知機構。');
      if (!['draft','reading','reproduced'].includes(n.status)) throw new Error('筆記狀態不符。');
      if (n.sourceUrl && !safeUrl(n.sourceUrl)) throw new Error('來源網址須為 http(s)。');
      if (required.some(k => n[k].length > 50000)) throw new Error('欄位長度過長。');
      return Object.fromEntries(['id', ...required].map(k => [k, n[k]]));
    });
  }
  function lineDraft(d, resources) {
    const sources = resources.filter(r => d.resourceIds.includes(r.id));
    return `【愛因斯坦理科實踐學院｜${d.name}】\n\n今天的問題：${d.practice.question}\n\n先理解：${d.topics.slice(0, 3).join('、')}。\n\n動手試試：${d.practice.method}\n\n留下成果：${d.practice.deliverable}\n\n官方延伸閱讀：\n${sources.slice(0, 2).map(r => `${r.title}\n${r.url}`).join('\n')}\n\n這是學習路線草稿，實作結果仍需驗證。\n郭南宏（官方帳號） @530pgchc`;
  }
  function noteMarkdown(n, d, institution) {
    return `# ${n.title}\n\n學門：${d?.name || n.disciplineId}\n機構：${institution?.name || '跨機構／未指定'}\n狀態：${({draft:'草稿',reading:'已讀來源（個人紀錄）',reproduced:'已重現（個人紀錄）'})[n.status]}\n更新：${n.updatedAt}\n\n## 問題\n${n.question}\n\n## 概念與假設\n${n.model}\n\n## 推導／實驗方法\n${n.method}\n\n## 結果與證據\n${n.evidence}\n\n## 限制與下一步\n${n.limits}\n\n## 來源\n${n.sourceUrl}\n`;
  }
  const api = {esc, normalize, matches, csv, safeUrl, pendulum, validateNotes, lineDraft, noteMarkdown};
  root.AcademyCore = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(globalThis);
