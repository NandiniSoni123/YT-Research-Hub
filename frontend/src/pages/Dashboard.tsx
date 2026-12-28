import { useEffect, useState } from "react";
import AppLayout from "../components/AppLayout";
import { getDashboard } from "../services/dashboardService";

interface DashboardStats {
  totalSearches: number;
  thisWeek: number;
  weeklyChange: number | null;
  savedCount: number;
  recentSearches: { keyword: string; time: string }[];
  topKeywords: { keyword: string; count: number }[];
  searchTrend: { date: string; label: string; count: number }[];
}

const Dashboard = () => {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);
  const trendMaximum = Math.max(
    ...(stats?.searchTrend.map((item) => item.count) ?? [0]),
    1,
  );

  const weeklyChangeLabel =
    stats?.weeklyChange === null || stats?.weeklyChange === undefined
      ? "No data from last week"
      : `${stats.weeklyChange >= 0 ? "+" : ""}${stats.weeklyChange}% vs last week`;

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const data = await getDashboard();
        setStats(data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchStats();
  }, []);

  return (
    <AppLayout title="Overview">
      {loading ? (
        <p className="empty-text">Loading...</p>
      ) : (
        <>
          <div className="stat-grid">
            <div className="stat-card">
              <div className="stat-card-header"><p className="stat-label">Total searches</p><i className="ti ti-search" /></div>
              <p className="stat-value">{stats?.totalSearches ?? 0}</p>
              <p className="stat-trend neutral">All saved topics</p>
            </div>
            <div className="stat-card">
              <div className="stat-card-header"><p className="stat-label">This week</p><i className="ti ti-calendar-week" /></div>
              <p className="stat-value">{stats?.thisWeek ?? 0}</p>
              <p className={`stat-trend ${stats?.weeklyChange !== null && (stats?.weeklyChange ?? 0) < 0 ? "neutral" : ""}`}>
                {weeklyChangeLabel}
              </p>
            </div>
            <div className="stat-card">
              <div className="stat-card-header"><p className="stat-label">Saved searches</p><i className="ti ti-bookmark" /></div>
              <p className="stat-value">{stats?.savedCount ?? 0}</p>
              <p className="stat-trend neutral">across your topics</p>
            </div>
          </div>

          <div className="dash-row">
            <div className="trend-card">
              <div className="trend-header">
                <div><p>Search trend</p><span>Last 7 days</span></div>
              </div>
              <div className="trend-bars">
                {stats?.searchTrend.map((item) => (
                  <div
                    key={item.date}
                    className={`trend-bar ${item.count === trendMaximum && item.count > 0 ? "peak" : ""}`}
                    style={{ height: `${item.count ? Math.max((item.count / trendMaximum) * 100, 8) : 4}%` }}
                    title={`${item.label}: ${item.count} searches`}
                  />
                ))}
              </div>
              <div className="trend-days">
                {stats?.searchTrend.map((item) => (
                  <span key={item.date}>{item.label}</span>
                ))}
              </div>
            </div>

            <div className="keywords-card">
              <p className="recent-title">Top keywords</p>
              {stats?.topKeywords?.length ? (
                stats.topKeywords.map((item, i) => (
                  <div className="keyword-row" key={i}>
                    <span>{item.keyword}</span>
                    <span className="keyword-count">{item.count}</span>
                  </div>
                ))
              ) : (
                <p className="empty-text">No data yet.</p>
              )}
            </div>
          </div>

          <div className="recent-card">
            <p className="recent-title">Recent searches</p>
            {stats?.recentSearches?.length ? (
              stats.recentSearches.map((item, i) => (
                <div className="recent-row" key={i}>
                  <span><i className="ti ti-search" /> {item.keyword}</span>
                  <span className="recent-time">{item.time}</span>
                </div>
              ))
            ) : (
              <p className="empty-text">No searches yet. Start researching a topic.</p>
            )}
          </div>
        </>
      )}
    </AppLayout>
  );
};

export default Dashboard;
