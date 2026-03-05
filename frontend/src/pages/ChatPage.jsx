import React, { useState, useRef, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Send, ArrowLeft, FileText, Loader2, Sparkles, BookOpen, Quote } from 'lucide-react';
import { apiService } from '../services/api';
import { useChatContext } from '../context/ChatContext';

const ChatPage = () => {
    const [input, setInput] = useState('');
    const { documentId, docMetadata, summary, chatHistory, addMessageToHistory, loading, setLoading, clearChat } = useChatContext();
    const [error, setError] = useState(null);
    const scrollRef = useRef(null);
    const navigate = useNavigate();

    useEffect(() => {
        if (!documentId) navigate('/');
    }, [documentId, navigate]);

    useEffect(() => {
        scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: 'smooth' });
    }, [chatHistory, loading]);

    const handleSend = async (e) => {
        e?.preventDefault();
        if (!input.trim() || loading) return;

        const question = input.trim();
        setInput('');
        setError(null);
        addMessageToHistory({ role: 'user', content: question });
        setLoading(true);

        try {
            const response = await apiService.askQuestion(question, documentId);
            addMessageToHistory({
                role: 'assistant',
                content: response.answer,
                sourcePage: response.source_page,
                confidence: response.confidence
            });
        } catch (err) {
            setError(err.error || 'An error occurred.');
        } finally {
            setLoading(false);
        }
    };

    if (!documentId) return null;

    return (
        <div className="app-container">
            {/* Sidebar */}
            <aside className="notebook-sidebar">
                <div className="sidebar-logo">
                    <Sparkles size={24} /> Notebook
                </div>

                <div className="doc-info-card">
                    <p className="doc-name">{docMetadata?.name}</p>
                    <div className="doc-meta">
                        <BookOpen size={12} style={{ marginRight: '4px' }} />
                        {docMetadata?.pages} pages
                    </div>
                </div>

                <h3 className="section-title">Highlights</h3>
                {summary && summary.length > 0 ? (
                    <ul className="highlights-list">
                        {summary.map((point, i) => (
                            <li key={i} className="highlight-item">{point}</li>
                        ))}
                    </ul>
                ) : (
                    <p className="doc-meta">No highlights available yet.</p>
                )}

                <div style={{ marginTop: 'auto' }}>
                    <button onClick={() => { clearChat(); navigate('/'); }} className="header-btn" style={{ width: '100%', justifyContent: 'center', border: '1px solid var(--border-color)' }}>
                        <ArrowLeft size={16} /> New Notebook
                    </button>
                </div>
            </aside>

            {/* Main Chat */}
            <main className="notebook-main">
                <div className="chat-scroller" ref={scrollRef}>
                    <div className="chat-width-limiter">
                        {chatHistory.length === 0 ? (
                            <div style={{ textAlign: 'center', marginTop: '10vh' }}>
                                <Quote size={48} color="var(--primary)" style={{ marginBottom: '1.5rem', opacity: 0.2 }} />
                                <h2 style={{ fontSize: '2rem', marginBottom: '1rem' }}>Ask anything about your notes</h2>
                                <p style={{ color: 'var(--text-secondary)' }}>I'll only use the information provided in your document to answer.</p>
                            </div>
                        ) : (
                            chatHistory.map((msg, i) => (
                                <div key={i} className={`message-row ${msg.role}`}>
                                    {msg.role === 'user' ? (
                                        <div className="user-bubble">{msg.content}</div>
                                    ) : (
                                        <div className="assistant-card">
                                            <div className="ans-text">{msg.content}</div>
                                            {msg.sourcePage && (
                                                <div className="citation-bar">
                                                    <span className="page-chip">Page {msg.sourcePage}</span>
                                                    {msg.confidence && (
                                                        <span className="conf-pill">Confidence: {(msg.confidence * 100).toFixed(0)}%</span>
                                                    )}
                                                </div>
                                            )}
                                        </div>
                                    )}
                                </div>
                            ))
                        )}

                        {loading && (
                            <div className="loading-indicator">
                                <Loader2 className="spinner" />
                                <span>Thinking...</span>
                            </div>
                        )}

                        {error && <div className="error-toast">{error}</div>}
                    </div>
                </div>

                {/* Input */}
                <div className="notebook-input-area">
                    <form className="input-pill" onSubmit={handleSend}>
                        <textarea
                            className="notebook-textarea"
                            placeholder="Type a question..."
                            value={input}
                            onChange={(e) => setInput(e.target.value)}
                            onKeyDown={(e) => {
                                if (e.key === 'Enter' && !e.shiftKey) {
                                    e.preventDefault();
                                    handleSend();
                                }
                            }}
                            rows={1}
                        />
                        <button type="submit" className="send-circle" disabled={!input.trim() || loading}>
                            <Send size={18} />
                        </button>
                    </form>
                </div>
            </main>
        </div>
    );
};

export default ChatPage;
