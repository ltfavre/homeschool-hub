// Site navigation: one row of sections in the header, plus a strip of tabs for the pages inside the current section.
(async () => {
  // [label, url, other paths that belong to the same tab]
  const PARENT = [
    { label: 'Today', pages: [['Today', '/agenda'], ['Courses', '/courses', ['/course']], ['Calendar', '/calendar']] },
    { label: 'Plan & teach', pages: [['Lesson plans', '/planner'], ['Materials', '/curriculum'], ['Prepare a week', '/batch-print', ['/daily-print']]] },
    { label: 'Schoolwork', pages: [['To-Do lists', '/todo'], ['Assignments', '/assignments']] },
    { label: 'Books', pages: [['Library', '/library', ['/books']], ['Core Knowledge', '/core-knowledge'], ['Syllabus', '/syllabus']] },
    { label: 'Records', pages: [['Grades', '/grading'], ['Attendance', '/attendance'], ['Report card', '/report-card']] },
  ];
  const STUDENT = [
    { label: 'Today', pages: [['Today', '/agenda']] },
    { label: 'My To-Do', pages: [['My To-Do', '/todo']] },
    { label: 'Courses', pages: [['Courses', '/courses', ['/course']], ['Assignments', '/assignments']] },
    { label: 'Calendar', pages: [['Calendar', '/calendar']] },
    { label: 'Library', pages: [['Library', '/library', ['/books']], ['Core Knowledge', '/core-knowledge']] },
  ];
  const ACCOUNT = [["Kids' screen", '/home-assistant'], ['Family accounts', '/accounts'], ['Import lessons', '/import.html']];

  try {
    const r = await fetch('/api/family/me');
    if (!r.ok) { location.replace('/login'); return; }
    const { user } = await r.json();
    const header = document.querySelector('.topbar');
    if (!header) return;

    const current = location.pathname.replace(/\.html$/, '').replace(/\/$/, '') || '/';
    const sections = user.role === 'parent' ? PARENT : STUDENT;
    const owns = ([, url, also = []]) => current === url || also.includes(current);
    const active = sections.find(s => s.pages.some(owns));
    const link = (text, url, isCurrent) => {
      const a = document.createElement('a');
      a.textContent = text;
      a.href = url;
      if (isCurrent) a.setAttribute('aria-current', 'page');
      return a;
    };

    let nav = header.querySelector('nav');
    if (!nav) { nav = document.createElement('nav'); header.append(nav); }
    nav.replaceChildren();
    nav.className = 'main-nav';
    nav.setAttribute('aria-label', 'Main navigation');
    for (const s of sections) nav.append(link(s.label, s.pages[0][1], s === active));

    const menu = document.createElement('details');
    menu.className = 'account-menu';
    const summary = document.createElement('summary');
    summary.textContent = user.display_name;
    summary.setAttribute('aria-label', 'Account menu for ' + user.display_name);
    const body = document.createElement('div');
    body.className = 'account-menu-body';
    if (user.role === 'parent') for (const [text, url] of ACCOUNT) body.append(link(text, url, current === url.replace(/\.html$/, '')));
    const logout = document.createElement('button');
    logout.type = 'button';
    logout.className = 'secondary';
    logout.textContent = 'Sign out';
    logout.onclick = async () => {
      await fetch('/api/family/logout', { method: 'POST', headers: { 'content-type': 'application/json' }, body: '{}' });
      location.replace('/login');
    };
    body.append(logout);
    menu.append(summary, body);
    nav.append(menu);
    header.classList.add('has-family-nav');

    // Tabs for the other pages in this section, shown only when the section has more than one page.
    document.querySelector('.section-tabs')?.remove();
    if (active && active.pages.length > 1) {
      const tabs = document.createElement('nav');
      tabs.className = 'section-tabs';
      tabs.setAttribute('aria-label', active.label + ' pages');
      for (const page of active.pages) tabs.append(link(page[0], page[1], owns(page)));
      header.after(tabs);
    }
  } catch (e) {
    console.error('Account navigation unavailable');
  }
})();
