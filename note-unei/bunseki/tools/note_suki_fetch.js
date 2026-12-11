// noteの公開APIから、記事ごとのスキ・コメント・価格・マガジンと、スキの付いた日時を集める。
// 使い方：ブラウザで https://note.com/api/v2/creators/cool_lilac6617 を開き、
// 開発者ツールのコンソール（またはClaudeの組み込みブラウザの javascript_tool）でこのファイルの中身を実行する。
// note.com はクラウドのコンテナからは接続できないため、ユーザーの端末のブラウザで動かす。
// 結果は window.NOTE_ROWS（記事ごと）と window.NOTE_LIKES（スキの日時）。スキをくれた人の名前は保存しない。
// 2026-12-11 作成（note-unei/bunseki/2026-12-11_suki-bunseki.md の取得に使用）
(async () => {
  const ID = 'cool_lilac6617';
  const sleep = ms => new Promise(s => setTimeout(s, ms));
  const get = u => fetch(u).then(r => r.json());
  const rows = {};
  // 1) 記事一覧（新しい順。公開APIは最大約600本で打ち切られる）
  for (let p = 1; p <= 200; p++) {
    const r = await get(`/api/v2/creators/${ID}/contents?kind=note&page=${p}`);
    for (const c of r.data.contents) rows[c.key] = { key: c.key, publish: c.publishAt, like: c.likeCount, comment: c.commentCount, price: c.price, name: c.name, mags: [] };
    if (r.data.isLastPage) break; await sleep(150);
  }
  // 2) マガジン経由で古い記事も拾う（1)で漏れた分）
  const mags = [];
  for (let p = 1; p <= 30; p++) {
    const r = await get(`/api/v2/creators/${ID}/contents?kind=magazine&page=${p}`);
    mags.push(...r.data.contents.map(c => ({ key: c.key, name: c.name })));
    if (r.data.isLastPage) break;
  }
  for (const m of mags) for (let p = 1; p < 60; p++) {
    const r = await get(`/api/v1/layout/magazine/${m.key}/section?page=${p}`);
    const cs = r.data.section.contents || [];
    for (const c of cs) { const e = rows[c.key] || (rows[c.key] = { key: c.key, publish: c.publish_at, like: c.like_count, comment: null, price: c.price, name: c.name, mags: [] }); e.mags.push(m.name); }
    if (r.data.section.is_last_page || !cs.length) break; await sleep(120);
  }
  // 3) コメント数が無い記事は1本ずつ
  for (const r of Object.values(rows).filter(r => r.comment == null)) { const j = await get(`/api/v3/notes/${r.key}`); r.comment = j.data.comment_count; r.like = j.data.like_count ?? r.like; await sleep(100); }
  // 4) スキの日時（ログインしてスキした人だけ。匿名のスキは件数のみ）。利用者IDは番号の順位だけに置き換える
  const likes = []; const count = {};
  for (const r of Object.values(rows).filter(r => r.like > 0)) {
    for (let p = 1; p < 10; p++) {
      const j = await get(`/api/v3/notes/${r.key}/likes?page=${p}&per=50`); const L = j.data.likes || [];
      for (const l of L) { likes.push({ key: r.key, t: l.created_at, u: l.user.id }); count[l.user.id] = (count[l.user.id] || 0) + 1; }
      if (L.length < 50) break;
    }
    await sleep(80);
  }
  const rank = Object.entries(count).sort((a, b) => b[1] - a[1]).map(x => +x[0]);
  window.NOTE_ROWS = Object.values(rows).sort((a, b) => a.publish < b.publish ? -1 : 1);
  window.NOTE_LIKES = likes.map(l => ({ key: l.key, t: l.t, liker: 'L' + (rank.indexOf(l.u) + 1) }));
  console.log('記事', window.NOTE_ROWS.length, 'スキ(ログイン)', window.NOTE_LIKES.length);
})();
