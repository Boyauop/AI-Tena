import { useEffect, useState } from "react";

import { fetchCurriculum } from "./api";
import type { Curriculum } from "./types";

const categories = [
  { value: "all", label: "All subjects" },
  { value: "basic-sciences", label: "Basic sciences" },
  { value: "disease-sciences", label: "Disease sciences" },
  { value: "pharmaceutical-sciences", label: "Pharmaceutical" },
  { value: "clinical-sciences", label: "Clinical sciences" },
  { value: "public-health", label: "Public health" },
  { value: "allied-health", label: "Allied health" },
];

const levels = ["Beginner", "Intermediate", "Advanced", "Professional"];

const iconGlyphs: Record<string, string> = {
  cell: "◉",
  anatomy: "⌘",
  pulse: "⌁",
  molecule: "✣",
  layers: "▤",
  microscope: "⌕",
  microbe: "⁕",
  capsule: "◒",
  stethoscope: "♧",
  surgery: "✳",
  child: "♡",
  care: "✚",
  globe: "◎",
  lab: "⚗",
  scan: "▧",
  movement: "↗",
  tooth: "◌",
};

export default function App() {
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("all");
  const [level, setLevel] = useState("Intermediate");
  const [curriculum, setCurriculum] = useState<Curriculum | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [reloadKey, setReloadKey] = useState(0);
  const [openSubjectSlug, setOpenSubjectSlug] = useState<string | null>(null);
  const [selectedTopic, setSelectedTopic] = useState<{ subject: string; title: string } | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    const timer = window.setTimeout(() => {
      setLoading(true);
      setError("");
      fetchCurriculum(search, category, controller.signal)
        .then(setCurriculum)
        .catch((cause: unknown) => {
          if (cause instanceof DOMException && cause.name === "AbortError") return;
          setError(cause instanceof Error ? cause.message : "Unable to load subjects.");
        })
        .finally(() => {
          if (!controller.signal.aborted) setLoading(false);
        });
    }, search ? 180 : 0);

    return () => {
      window.clearTimeout(timer);
      controller.abort();
    };
  }, [search, category, reloadKey]);

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <a className="brand" href="#" aria-label="AI Tena home">
          <span className="brand-mark" aria-hidden="true">✚</span>
          <span className="brand-name">AI <b>Tena</b><small>HEALTH LEARNING</small></span>
        </a>
        <div className="side-label">YOUR LEARNING</div>
        <nav className="primary-nav" aria-label="Main navigation">
          <a className="nav-item active" href="#subjects"><span aria-hidden="true">▦</span> Explore subjects</a>
          <span className="nav-item disabled" aria-disabled="true"><span aria-hidden="true">◷</span> Continue learning <em>Soon</em></span>
          <span className="nav-item disabled" aria-disabled="true"><span aria-hidden="true">▤</span> My library <em>Soon</em></span>
        </nav>
        <div className="side-divider" />
        <div className="side-label">LEARNING TOOLS</div>
        <nav className="primary-nav" aria-label="Learning tools">
          <span className="nav-item disabled" aria-disabled="true"><span aria-hidden="true">✧</span> AI tutor <em>Soon</em></span>
          <span className="nav-item disabled" aria-disabled="true"><span aria-hidden="true">☷</span> Practice questions <em>Soon</em></span>
          <span className="nav-item disabled" aria-disabled="true"><span aria-hidden="true">▧</span> Visual learning <em>Soon</em></span>
        </nav>
        <div className="sidebar-spacer" />
        <div className="sidebar-note">
          <span className="note-icon" aria-hidden="true">✦</span>
          <strong>Curiosity fuels care.</strong>
          <p>Build your health-science knowledge, one idea at a time.</p>
        </div>
        <div className="profile">
          <div className="avatar">T</div>
          <div><strong>Guest learner</strong><small>Personal learning profile coming soon</small></div>
          <span className="profile-menu" aria-hidden="true">···</span>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="breadcrumb">Learning space <span>/</span> <b>Explore</b></div>
          <div className="topbar-actions">
            <span className="language-button" title="English interface; additional languages are planned.">EN <span>⌄</span></span>
            <a className="help-button" href="#about" aria-label="About AI Tena">i</a>
          </div>
        </header>

        <div className="content-wrap">
          <section className="welcome-row">
            <div>
              <div className="eyebrow"><span className="eyebrow-dot" /> YOUR GLOBAL HEALTH LEARNING COMPANION</div>
              <h1>Learn health.<br /><span>Understand science.</span></h1>
              <p className="welcome-copy">A world of health sciences, made easier to explore.<br className="desktop-break" /> Start with a subject that sparks your curiosity.</p>
            </div>
            <div className="hero-art" aria-hidden="true">
              <div className="art-ring ring-one" />
              <div className="art-ring ring-two" />
              <div className="art-orbit orbit-one" />
              <div className="art-orbit orbit-two" />
              <div className="art-cross">✚</div>
              <span className="art-dot dot-one" />
              <span className="art-dot dot-two" />
            </div>
          </section>

          <section className="search-panel" aria-label="Find a subject or topic">
            <label htmlFor="curriculum-search">What would you like to learn?</label>
            <div className="search-controls">
              <div className="search-box">
                <span className="search-icon" aria-hidden="true">⌕</span>
                <input
                  id="curriculum-search"
                  type="search"
                  placeholder="Search a subject or topic..."
                  value={search}
                  onChange={(event) => setSearch(event.target.value)}
                />
              </div>
              <div className="level-select">
                <span className="level-label">MY LEVEL</span>
                <select aria-label="Learning level" value={level} onChange={(event) => setLevel(event.target.value)}>
                  {levels.map((item) => <option key={item}>{item}</option>)}
                </select>
                <span className="select-chevron" aria-hidden="true">⌄</span>
              </div>
            </div>
          </section>

          <section className="stats-row" aria-label="Curriculum overview">
            <div className="stat"><strong>{curriculum?.total_subjects ?? "—"}</strong><span>subjects to explore</span></div>
            <div className="stat-separator" />
            <div className="stat"><strong>{curriculum?.total_topics ?? "—"}</strong><span>learning topics</span></div>
            <div className="stat-separator" />
            <div className="stat"><strong>{curriculum?.total_domains ?? "—"}</strong><span>health-science domains</span></div>
            <div className="stats-annotation"><span aria-hidden="true">✳</span> Curated for every stage of learning</div>
          </section>

          <section id="subjects" className="subjects-section">
            <div className="section-heading">
              <div>
                <div className="eyebrow section-eyebrow">THE KNOWLEDGE LIBRARY</div>
                <h2>Explore health sciences</h2>
                <p>Choose a field to discover its core topics and concepts.</p>
              </div>
              <div className="subject-count">{curriculum?.total_subjects ?? 0} subjects <span>↗</span></div>
            </div>
            <div className="category-tabs" role="group" aria-label="Filter subjects by domain">
              {categories.map((item) => (
                <button
                  className={category === item.value ? "category-tab selected" : "category-tab"}
                  key={item.value}
                  onClick={() => setCategory(item.value)}
                  type="button"
                  aria-pressed={category === item.value}
                >
                  {item.label}
                </button>
              ))}
            </div>

            {error && (
              <div className="state-card error-state" role="alert">
                <strong>We couldn’t load the learning library.</strong>
                <p>{error}</p>
                <button type="button" onClick={() => setReloadKey((value) => value + 1)}>Try again</button>
              </div>
            )}
            {loading && !error && (
              <div className="state-card" role="status">Loading the health-science library…</div>
            )}
            {!loading && !error && curriculum?.subjects.length === 0 && (
              <div className="state-card empty-state">
                <strong>No matching subjects yet</strong>
                <p>Try another search or choose a different health-science domain.</p>
                <button type="button" onClick={() => { setSearch(""); setCategory("all"); }}>Clear filters</button>
              </div>
            )}
            {!loading && !error && curriculum && curriculum.subjects.length > 0 && (
              <div className="subject-grid">
                {curriculum.subjects.map((subject, index) => (
                  <article className={`subject-card accent-${index % 6}`} key={subject.slug}>
                    <div className="card-top">
                      <span className="subject-icon" aria-hidden="true">{iconGlyphs[subject.icon] ?? "✧"}</span>
                      <span className="topic-count">{subject.topics.length} topics <span aria-hidden="true">↗</span></span>
                    </div>
                    <h3>{subject.title}</h3>
                    <p className="subject-description">{subject.description}</p>
                    <div className="topic-list" aria-label={`Topics in ${subject.title}`}>
                      {subject.topics.slice(0, 3).map((topic) => (
                        <span className="topic-chip" key={topic.slug}>{topic.title}</span>
                      ))}
                      {subject.topics.length > 3 && <span className="topic-more">+{subject.topics.length - 3} more</span>}
                    </div>
                    <button
                      className="card-link"
                      type="button"
                      aria-expanded={openSubjectSlug === subject.slug}
                      aria-label={`${openSubjectSlug === subject.slug ? "Hide" : "Explore"} ${subject.title} topics`}
                      onClick={() => setOpenSubjectSlug((current) => current === subject.slug ? null : subject.slug)}
                    >
                      {openSubjectSlug === subject.slug ? "Hide topics" : "Explore subject"}
                      <span aria-hidden="true">{openSubjectSlug === subject.slug ? "−" : "→"}</span>
                    </button>
                    {openSubjectSlug === subject.slug && (
                      <div className="expanded-topics">
                        <span className="expanded-label">CHOOSE A TOPIC</span>
                        <div className="expanded-topic-list">
                          {subject.topics.map((topic) => (
                            <button
                              className="expanded-topic"
                              key={topic.slug}
                              type="button"
                              onClick={() => setSelectedTopic({ subject: subject.title, title: topic.title })}
                            >
                              {topic.title}<span aria-hidden="true">↗</span>
                            </button>
                          ))}
                        </div>
                      </div>
                    )}
                  </article>
                ))}
              </div>
            )}
            {selectedTopic && (
              <div className="topic-preview" aria-live="polite">
                <div>
                  <span className="expanded-label">SELECTED TOPIC · {level.toUpperCase()} LEVEL</span>
                  <h3>{selectedTopic.title}</h3>
                  <p>{selectedTopic.subject} · Topic browsing is ready. Source-grounded notes, quizzes, and tutoring are planned for a later milestone.</p>
                </div>
                <button type="button" onClick={() => setSelectedTopic(null)} aria-label="Clear selected topic">×</button>
              </div>
            )}
          </section>

          <footer className="footer" id="about">
            <span>AI Tena <b>·</b> Learn health. Understand science. Advance knowledge.</span>
            <span className="education-note"><span aria-hidden="true">ⓘ</span> For education, not personal medical advice.</span>
          </footer>
        </div>
      </main>
    </div>
  );
}
