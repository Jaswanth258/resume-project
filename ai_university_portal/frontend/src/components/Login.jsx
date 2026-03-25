import React, { useState } from 'react';

const Login = ({ onLogin }) => {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);

    const handleSeed = async () => {
        setLoading(true);
        try {
            await fetch('http://localhost:8000/seed-data', { method: 'POST' });
            alert('Demo data seeded successfully!');
        } catch (err) {
            alert('Failed to seed data');
        } finally {
            setLoading(false);
        }
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');

        const params = new URLSearchParams();
        params.append('username', email);
        params.append('password', password);

        try {
            const response = await fetch('http://localhost:8000/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: params,
            });

            if (response.ok) {
                const data = await response.json();
                onLogin(data.access_token);
            } else {
                const errData = await response.json();
                setError(errData.detail || 'Invalid email or password');
            }
        } catch (err) {
            setError('Server connection failed. Is the backend running?');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="login-container">
            <div className="glass-card login-card">
                <h2 className="gradient-text">University Portal</h2>
                <p className="subtitle">Sign in to your academic dashboard</p>
                
                <form onSubmit={handleSubmit}>
                    <div className="input-group">
                        <label>Email Address</label>
                        <input 
                            type="email" 
                            value={email} 
                            onChange={(e) => setEmail(e.target.value)}
                            placeholder="name@university.edu"
                            required 
                        />
                    </div>
                    <div className="input-group">
                        <label>Password</label>
                        <input 
                            type="password" 
                            value={password} 
                            onChange={(e) => setPassword(e.target.value)}
                            placeholder="••••••••"
                            required 
                        />
                    </div>
                    
                    {error && <div className="error-message">{error}</div>}
                    
                    <button type="submit" className="login-btn" disabled={loading}>
                        {loading ? 'Authenticating...' : 'Sign In'}
                    </button>
                </form>

                <button 
                    onClick={handleSeed}
                    className="seed-btn"
                    style={{ 
                        marginTop: '1rem', 
                        fontSize: '0.7rem', 
                        background: 'none', 
                        border: '1px solid rgba(255,255,255,0.1)',
                        color: '#64748b'
                    }}
                >
                    Reseed Demo Data
                </button>
                
                <div className="login-footer">
                    <p>Default Student: student@university.edu / password123</p>
                    <p>Default Admin: admin@university.edu / admin123</p>
                </div>
            </div>
            
            <style>{`
                .login-container {
                    height: 100vh;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    background: radial-gradient(circle at top right, #1a1a2e, #16213e);
                    color: white;
                }
                .login-card {
                    padding: 3rem;
                    width: 400px;
                    text-align: center;
                    background: rgba(255, 255, 255, 0.05);
                    backdrop-filter: blur(10px);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 20px;
                }
                .gradient-text {
                    background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    font-size: 2rem;
                    font-weight: 800;
                    margin-bottom: 0.5rem;
                }
                .subtitle {
                    color: #94a3b8;
                    margin-bottom: 2rem;
                }
                .input-group {
                    text-align: left;
                    margin-bottom: 1.5rem;
                }
                .input-group label {
                    display: block;
                    color: #e2e8f0;
                    margin-bottom: 0.5rem;
                    font-size: 0.9rem;
                }
                .input-group input {
                    width: 100%;
                    padding: 0.8rem;
                    background: rgba(255, 255, 255, 0.05);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 8px;
                    color: white;
                    outline: none;
                }
                .input-group input:focus {
                    border-color: #6366f1;
                }
                .login-btn {
                    width: 100%;
                    padding: 1rem;
                    background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
                    border: none;
                    border-radius: 8px;
                    color: white;
                    font-weight: 600;
                    cursor: pointer;
                    margin-top: 1rem;
                    transition: transform 0.2s;
                }
                .login-btn:hover:not(:disabled) {
                    transform: translateY(-2px);
                    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
                }
                .error-message {
                    color: #fb7185;
                    font-size: 0.85rem;
                    margin-bottom: 1rem;
                }
                .login-footer {
                    margin-top: 2rem;
                    font-size: 0.75rem;
                    color: #64748b;
                    line-height: 1.5;
                }
            `}</style>
        </div>
    );
};

export default Login;
