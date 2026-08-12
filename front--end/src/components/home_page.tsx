import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import "../styles/home_page.css";

const HomePage: React.FC = () => {
    const navigate = useNavigate();
    const [userEmail, setUserEmail] = useState<string | null>(null);

    useEffect(() => {
        const storedEmail = localStorage.getItem("email_id");
        if (storedEmail) {
            setUserEmail(storedEmail);
        }
    }, []);

    const handleLogout = () => {
        localStorage.removeItem("email_id");
        localStorage.removeItem("dev_otp");
        localStorage.removeItem("isAuthenticated");
        navigate("/login");
    };

    return (
        <div className="home-container">
            <div className="home-card">
                <div className="home-header">
                    <span className="home-badge">Online</span>
                    <h1>Welcome Back!</h1>
                    <p className="home-subtitle">
                        {userEmail ? (
                            <>Logged in as <strong className="user-email">{userEmail}</strong></>
                        ) : (
                            "You are currently exploring as a guest."
                        )}
                    </p>
                </div>

                <div className="home-actions">
                    {userEmail ? (
                        <div className="status-box success-box">
                            <h3>✓ Authentication Verified</h3>
                            <p>Your session is active and connected to the backend API server.</p>
                            <button className="logout-btn" onClick={handleLogout}>
                                Log Out
                            </button>
                        </div>
                    ) : (
                        <div className="status-box guest-box">
                            <h3>Guest Session</h3>
                            <p>Please log in or register to access all backend features.</p>
                            <button className="login-nav-btn" onClick={() => navigate("/login")}>
                                Go to Login / Signup
                            </button>
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default HomePage;
