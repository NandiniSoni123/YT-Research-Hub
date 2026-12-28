import { NavLink } from "react-router-dom";

const Sidebar = () => {
  return (
    <div className="app-sidebar">
      <div className="sidebar-logo">
        <i className="ti ti-player-play" />
      </div>

      <NavLink
        to="/dashboard"
        className={({ isActive }) => `sidebar-icon ${isActive ? "active" : ""}`}
        title="Dashboard"
        aria-label="Dashboard"
      >
        <i className="ti ti-layout-dashboard" />
      </NavLink>

      <NavLink
        to="/research"
        className={({ isActive }) => `sidebar-icon ${isActive ? "active" : ""}`}
        title="Research"
        aria-label="Research"
      >
        <i className="ti ti-search" />
      </NavLink>

      <NavLink
        to="/history"
        className={({ isActive }) => `sidebar-icon ${isActive ? "active" : ""}`}
        title="Search history"
        aria-label="Search history"
      >
        <i className="ti ti-clock" />
      </NavLink>

    </div>
  );
};

export default Sidebar;
