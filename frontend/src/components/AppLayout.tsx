import { useEffect, useRef, useState, type ReactNode } from "react";
import { useNavigate } from "react-router-dom";
import Sidebar from "./Sidebar";
import { useAuth } from "../context/AuthContext";
import { getCurrentUser } from "../services/authService";

interface AppLayoutProps {
  title: string;
  children: ReactNode;
}

interface NotificationItem {
  id: number;
  title: string;
  message: string;
  time: string;
  type: "info" | "success" | "warning";
  unread: boolean;
}

const INITIAL_NOTIFICATIONS: NotificationItem[] = [
  {
    id: 1,
    title: "YouTube Engine Ready",
    message: "YouTube Data API and Semantic Relevance models are active.",
    time: "Just now",
    type: "success",
    unread: true,
  },
  {
    id: 2,
    title: "Creator Tip",
    message: "Topics with >70% relevance and high view velocity have the highest CTR potential.",
    time: "10m ago",
    type: "info",
    unread: true,
  },
  {
    id: 3,
    title: "Database Synchronized",
    message: "PostgreSQL search sessions and analytics are connected.",
    time: "1h ago",
    type: "info",
    unread: false,
  },
];

const AppLayout = ({ title, children }: AppLayoutProps) => {
  const { logout } = useAuth();
  const navigate = useNavigate();
  const [userData, setUserData] = useState<{ id?: number; username: string; email?: string }>({
    username: "",
    email: "",
  });

  const [isProfileOpen, setIsProfileOpen] = useState(false);
  const [isNotificationsOpen, setIsNotificationsOpen] = useState(false);
  const [notifications, setNotifications] = useState<NotificationItem[]>(INITIAL_NOTIFICATIONS);
  const [searchQuery, setSearchQuery] = useState("");

  const popoverRef = useRef<HTMLDivElement>(null);

  const unreadCount = notifications.filter((n) => n.unread).length;

  useEffect(() => {
    getCurrentUser()
      .then((user) => setUserData(user))
      .catch(() => undefined);
  }, []);

  // Close menus when clicking outside
  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (popoverRef.current && !popoverRef.current.contains(event.target as Node)) {
        setIsProfileOpen(false);
        setIsNotificationsOpen(false);
      }
    };
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  const handleMarkAllRead = () => {
    setNotifications(notifications.map((n) => ({ ...n, unread: false })));
  };

  const handleTopSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate("/research");
    }
  };

  const usernameDisplay = userData.username || "Creator";
  const avatarLetter = (usernameDisplay.slice(0, 1) || "C").toUpperCase();

  return (
    <div className="app-shell">
      <Sidebar />
      <div className="app-main">
        <header className="app-topbar">
          <div>
            <p className="workspace-label">Creator workspace</p>
            <h1 className="app-page-title">{title}</h1>
          </div>

          <div className="app-topbar-actions" ref={popoverRef}>
            {/* Quick Global Search */}
            <form onSubmit={handleTopSearch} className="topbar-search-form">
              <i className="ti ti-search" style={{ color: "var(--light-muted)", fontSize: "14px" }} />
              <input
                type="text"
                placeholder="Search topics..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="topbar-search-input"
              />
            </form>

            {/* Notification Bell */}
            <div className="notification-btn-wrapper">
              <button
                className="topbar-icon-btn"
                type="button"
                onClick={() => {
                  setIsNotificationsOpen(!isNotificationsOpen);
                  setIsProfileOpen(false);
                }}
                aria-label="Notifications"
                title="Notifications"
              >
                <i className="ti ti-bell" />
                {unreadCount > 0 && <span className="notification-badge" />}
              </button>

              {/* Notification Popover Dropdown */}
              {isNotificationsOpen && (
                <div className="topbar-popover notifications-popover">
                  <div className="popover-header">
                    <h4>Notifications</h4>
                    {unreadCount > 0 && (
                      <button type="button" onClick={handleMarkAllRead} className="popover-clear-btn">
                        Mark all as read
                      </button>
                    )}
                  </div>
                  <div className="notifications-list">
                    {notifications.map((item) => (
                      <div key={item.id} className={`notification-item ${item.unread ? "unread" : ""}`}>
                        <div className={`notification-icon ${item.type}`}>
                          <i
                            className={
                              item.type === "success"
                                ? "ti ti-check"
                                : item.type === "warning"
                                ? "ti ti-alert-triangle"
                                : "ti ti-info-circle"
                            }
                          />
                        </div>
                        <div className="notification-text">
                          <p>{item.title}</p>
                          <span>{item.message}</span>
                          <div style={{ fontSize: "10px", color: "var(--light-muted)", marginTop: "4px" }}>
                            {item.time}
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>

            {/* Dynamic User Profile Menu */}
            <div
              className="topbar-user"
              onClick={() => {
                setIsProfileOpen(!isProfileOpen);
                setIsNotificationsOpen(false);
              }}
              title="Click to view profile & actions"
            >
              <div className="topbar-avatar">{avatarLetter}</div>
              <span>{usernameDisplay}</span>
              <i
                className={`ti ${isProfileOpen ? "ti-chevron-up" : "ti-chevron-down"}`}
                style={{ fontSize: "12px", color: "var(--light-muted)", marginLeft: "4px" }}
              />
            </div>

            {/* Profile Popover Dropdown */}
            {isProfileOpen && (
              <div className="topbar-popover profile-popover">
                <div className="profile-card-header">
                  <div className="profile-avatar-lg">{avatarLetter}</div>
                  <div className="profile-info">
                    <p className="profile-name">{usernameDisplay}</p>
                    <p className="profile-email">{userData.email || "creator@ytresearch.com"}</p>
                  </div>
                </div>

                <div className="profile-menu-list">
                  <button
                    type="button"
                    className="profile-menu-item"
                    onClick={() => {
                      setIsProfileOpen(false);
                      navigate("/dashboard");
                    }}
                  >
                    <i className="ti ti-layout-dashboard" />
                    Overview
                  </button>

                  <button
                    type="button"
                    className="profile-menu-item"
                    onClick={() => {
                      setIsProfileOpen(false);
                      navigate("/research");
                    }}
                  >
                    <i className="ti ti-search" />
                    Research Studio
                  </button>

                  <button
                    type="button"
                    className="profile-menu-item"
                    onClick={() => {
                      setIsProfileOpen(false);
                      navigate("/history");
                    }}
                  >
                    <i className="ti ti-clock" />
                    Search History
                  </button>

                  <div style={{ height: "1px", background: "var(--light-line)", margin: "4px 0" }} />

                  <button
                    type="button"
                    className="profile-menu-item logout"
                    onClick={handleLogout}
                  >
                    <i className="ti ti-logout" />
                    Sign Out
                  </button>
                </div>
              </div>
            )}
          </div>
        </header>

        <div className="app-content">{children}</div>
      </div>
    </div>
  );
};

export default AppLayout;
