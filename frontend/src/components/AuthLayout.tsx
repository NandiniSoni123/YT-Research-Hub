import type { ReactNode } from "react";

interface AuthLayoutProps {
  title: string;
  subtitle: string;
  children: ReactNode;
  variant?: "login" | "register";
}

const AuthLayout = ({ title, subtitle, children, variant = "login" }: AuthLayoutProps) => {
  return (
    <div className="auth-wrapper">
      <div className="auth-container">
        <div className="auth-brand-panel">
          <div className="auth-grid-bg">
            {Array.from({ length: 20 }).map((_, i) => (
              <div key={i} className={`auth-grid-cell ${i % 4 === 1 ? "accent-1" : i % 5 === 0 ? "accent-2" : i % 7 === 0 ? "accent-3" : ""}`} />
            ))}
          </div>
          <div className="auth-grid-overlay" />

          <div className="auth-logo">
            <div className="auth-logo-icon">
              <i className="ti ti-player-play" />
            </div>
            <span>YT Research Hub</span>
          </div>

          <div className="auth-brand-text">
            {variant === "login" ? (
              <>
                <p className="auth-headline">Your next video starts with the right idea.</p>
                <p className="auth-tagline">Trends, keywords and competitor signals, built for creators.</p>
              </>
            ) : (
              <>
                <p className="auth-headline">Stop guessing. Start researching.</p>
                <ul className="auth-checklist">
                  <li><i className="ti ti-check" /> Trend and keyword insights</li>
                  <li><i className="ti ti-check" /> Competitor breakdowns</li>
                  <li><i className="ti ti-check" /> Free to get started</li>
                </ul>
              </>
            )}
          </div>

          <div className="auth-badges">
            <span>12k+ searches</span>
            <span>3.4k creators</span>
          </div>
        </div>

        <div className="auth-form-panel">
          <p className="auth-title">{title}</p>
          <p className="auth-subtitle">{subtitle}</p>
          {children}
        </div>
      </div>
    </div>
  );
};

export default AuthLayout;