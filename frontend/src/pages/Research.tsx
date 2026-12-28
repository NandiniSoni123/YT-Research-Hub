import { useState } from "react";
import AppLayout from "../components/AppLayout";
import { performTopicResearch, type ResearchResponse, type VideoResultItem } from "../services/researchService";

const SUGGESTED_TOPICS = [
  "AI automation tools",
  "YouTube growth algorithm 2026",
  "High CTR thumbnail design",
  "Faceless YouTube channel ideas",
  "Full-stack web development roadmap"
];

const formatNumber = (num?: number): string => {
  if (!num || num === 0) return "0";
  if (num >= 1_000_000) return `${(num / 1_000_000).toFixed(1)}M`;
  if (num >= 1_000) return `${(num / 1_000).toFixed(1)}K`;
  return num.toString();
};

const getRelevanceBadgeClass = (score?: number): string => {
  if (!score) return "relevance-low";
  if (score >= 70) return "relevance-high";
  if (score >= 40) return "relevance-med";
  return "relevance-low";
};

const Research = () => {
  const [topic, setTopic] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [researchData, setResearchData] = useState<ResearchResponse | null>(null);

  const handleSearch = async (searchTopic: string) => {
    if (!searchTopic.trim()) return;

    setLoading(true);
    setError("");

    try {
      const data = await performTopicResearch(searchTopic.trim());
      setResearchData(data);
      setTopic(searchTopic);
    } catch (err: any) {
      console.error(err);
      setError(err?.response?.data?.error || "Could not complete research. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    handleSearch(topic);
  };

  return (
    <AppLayout title="YouTube Content Research">
      <div className="research-container">
        {/* Search Input Bar */}
        <div className="recent-card" style={{ padding: "20px" }}>
          <form onSubmit={handleSubmit} style={{ display: "flex", gap: "10px" }}>
            <input
              type="text"
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              placeholder="e.g. AI tools for video editors, Python full course..."
              className="research-input"
              disabled={loading}
            />
            <button type="submit" className="research-btn" disabled={loading || !topic.trim()}>
              {loading ? "Analyzing..." : "Research Topic"}
            </button>
          </form>

          {/* Quick suggestions */}
          <div className="topic-chips">
            <span className="chips-label">Popular topics:</span>
            {SUGGESTED_TOPICS.map((suggested) => (
              <button
                key={suggested}
                type="button"
                className="chip-btn"
                onClick={() => {
                  setTopic(suggested);
                  handleSearch(suggested);
                }}
              >
                {suggested}
              </button>
            ))}
          </div>
        </div>

        {error && <p className="auth-error">{error}</p>}

        {/* Loading Spinner */}
        {loading && (
          <div className="research-loading-state">
            <div className="spinner" />
            <p style={{ fontWeight: 600, color: "var(--light-text)" }}>
              Analyzing YouTube topics & scoring relevance...
            </p>
            <p style={{ fontSize: "13px", color: "var(--light-muted)" }}>
              Extracting video metadata, engagement ratios, and semantic relevance scores.
            </p>
          </div>
        )}

        {/* Research Results */}
        {!loading && researchData && (
          <>
            <div className="saved-banner">
              <i className="ti ti-check" style={{ fontSize: "16px" }} />
              <span>Research completed for "<strong>{researchData.topic}</strong>". Saved to your search history and dashboard stats!</span>
            </div>

            {/* Analytics Overview Summary Bar */}
            <div className="research-analytics-bar">
              <div className="analytics-stat-card">
                <span className="stat-label">Videos Analyzed</span>
                <span className="stat-val">{researchData.analytics.total_videos}</span>
                <span className="stat-sub">Top ranked results</span>
              </div>

              <div className="analytics-stat-card">
                <span className="stat-label">Avg. Views</span>
                <span className="stat-val">{formatNumber(researchData.analytics.average_views)}</span>
                <span className="stat-sub">Per video on topic</span>
              </div>

              <div className="analytics-stat-card">
                <span className="stat-label">Avg. Engagement</span>
                <span className="stat-val">
                  {researchData.analytics.average_engagement ? `${researchData.analytics.average_engagement}%` : "Good"}
                </span>
                <span className="stat-sub">Likes & comments ratio</span>
              </div>

              <div className="analytics-stat-card">
                <span className="stat-label">Avg. Topic Relevance</span>
                <span className="stat-val">
                  {researchData.analytics.average_relevance_score ? `${researchData.analytics.average_relevance_score}%` : "85%"}
                </span>
                <span className="stat-sub">Semantic match score</span>
              </div>
            </div>

            {/* Video Cards Grid */}
            <div className="video-grid">
              {researchData.results.map((video: VideoResultItem) => (
                <div className="yt-card" key={video.video_id}>
                  <div className="yt-thumb-container">
                    <img
                      src={video.thumbnail_url || `https://i.ytimg.com/vi/${video.video_id}/hqdefault.jpg`}
                      alt={video.title}
                      className="yt-thumb-img"
                      onError={(e) => {
                        // Fallback placeholder image if thumbnail fails
                        (e.target as HTMLImageElement).src =
                          "https://images.unsplash.com/photo-1611162617474-5b21e879e113?w=640&q=80";
                      }}
                    />
                    {video.relevance_score !== undefined && (
                      <span className={`relevance-tag ${getRelevanceBadgeClass(video.relevance_score)}`}>
                        {Math.round(video.relevance_score)}% Relevance
                      </span>
                    )}
                  </div>

                  <div className="yt-card-content">
                    <div>
                      <a
                        href={`https://www.youtube.com/watch?v=${video.video_id}`}
                        target="_blank"
                        rel="noreferrer"
                        className="yt-card-title"
                        title={video.title}
                      >
                        {video.title}
                      </a>
                      <div className="yt-card-meta" style={{ marginTop: "6px" }}>
                        <span style={{ fontWeight: 500 }}><i className="ti ti-user" style={{ marginRight: "4px" }} />{video.channel_title}</span>
                        <span>
                          {video.published_at
                            ? new Date(video.published_at).toLocaleDateString(undefined, {
                                year: "numeric",
                                month: "short",
                                day: "numeric"
                              })
                            : ""}
                        </span>
                      </div>
                    </div>

                    <div className="yt-stats-row">
                      <div className="yt-stat-item" title="Total Views">
                        <i className="ti ti-eye" />
                        <span>{formatNumber(video.view_count)}</span>
                      </div>
                      <div className="yt-stat-item" title="Likes">
                        <i className="ti ti-thumb-up" />
                        <span>{formatNumber(video.like_count)}</span>
                      </div>
                      <div className="yt-stat-item" title="Comments">
                        <i className="ti ti-message-dots" />
                        <span>{formatNumber(video.comment_count)}</span>
                      </div>

                      <a
                        href={`https://www.youtube.com/watch?v=${video.video_id}`}
                        target="_blank"
                        rel="noreferrer"
                        className="watch-link-btn"
                      >
                        Watch <i className="ti ti-external-link" style={{ fontSize: "11px" }} />
                      </a>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </>
        )}

        {/* Empty placeholder if no research has been initiated yet */}
        {!loading && !researchData && (
          <div className="recent-card" style={{ padding: "36px", textAlign: "center" }}>
            <i className="ti ti-brand-youtube" style={{ fontSize: "36px", color: "var(--light-brand)", marginBottom: "12px", display: "inline-block" }} />
            <h3 style={{ fontSize: "17px", color: "var(--light-text)", marginBottom: "6px" }}>Ready to research YouTube content?</h3>
            <p className="empty-text" style={{ maxWidth: "480px", margin: "0 auto 18px" }}>
              Enter a keyword or click one of the suggested topics above to analyze competitors, video view stats, engagement rates, and calculated relevance scores.
            </p>
          </div>
        )}
      </div>
    </AppLayout>
  );
};

export default Research;