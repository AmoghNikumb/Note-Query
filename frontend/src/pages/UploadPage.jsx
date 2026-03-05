import React, { useState, useCallback } from 'react';
import { useNavigate } from 'react-router-dom';
import { UploadCloud, FileText, AlertCircle, CheckCircle2, Loader2 } from 'lucide-react';
import { apiService } from '../services/api';
import { useChatContext } from '../context/ChatContext';

const UploadPage = () => {
    const [dragActive, setDragActive] = useState(false);
    const [file, setFile] = useState(null);
    const [uploadProgress, setUploadProgress] = useState(0);
    const { setDocumentId, setDocMetadata, setSummary, loading, setLoading, error, setError } = useChatContext();
    const navigate = useNavigate();

    const handleDrag = useCallback((e) => {
        e.preventDefault(); e.stopPropagation();
        if (e.type === 'dragenter' || e.type === 'dragover') setDragActive(true);
        else if (e.type === 'dragleave') setDragActive(false);
    }, []);

    const handleDrop = useCallback((e) => {
        e.preventDefault(); e.stopPropagation();
        setDragActive(false);
        if (e.dataTransfer.files?.[0]) {
            const droppedFile = e.dataTransfer.files[0];
            if (droppedFile.type === 'application/pdf') {
                setFile(droppedFile);
                setError(null);
            } else {
                setError('Please upload a PDF file.');
            }
        }
    }, []);

    const handleUpload = async () => {
        if (!file) return;
        setLoading(true);
        setError(null);
        try {
            const response = await apiService.uploadPDF(file, (p) => {
                setUploadProgress(Math.round((p.loaded * 100) / p.total));
            });
            setDocumentId(response.document_id);
            setDocMetadata({ name: response.document_name, pages: response.pages });

            // Fetch summary immediately
            try {
                const summaryRes = await apiService.getSummary(response.document_id);
                setSummary(summaryRes.summary);
            } catch (e) {
                console.error("Summary error:", e);
            }

            navigate('/chat');
        } catch (err) {
            setError(err.error || 'Upload failed.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="notebook-main" style={{ height: '100vh', justifyContent: 'center', alignItems: 'center' }}>
            <div className="sidebar-logo" style={{ position: 'absolute', top: '2rem', left: '2rem' }}>
                <FileText /> Handwritten RAG
            </div>

            <div style={{ maxWidth: '480px', width: '90%', textAlign: 'center' }}>
                <h1 style={{ fontSize: '2.5rem', marginBottom: '1rem', fontWeight: '700' }}>Get started</h1>
                <p style={{ color: 'var(--text-secondary)', marginBottom: '2.5rem' }}>
                    Upload your handwritten notes to create your personalized research assistant.
                </p>

                <div
                    className={`dropzone ${dragActive ? 'active' : ''}`}
                    onDragOver={handleDrag} onDragEnter={handleDrag} onDragLeave={handleDrag} onDrop={handleDrop}
                    style={{ height: '240px', display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', border: '2px dashed var(--border-color)', borderRadius: '24px', cursor: 'pointer', background: 'white' }}
                >
                    <input
                        type="file" accept=".pdf"
                        style={{ position: 'absolute', width: '100%', height: '100%', opacity: 0, cursor: 'pointer' }}
                        onChange={(e) => setFile(e.target.files[0])}
                        disabled={loading}
                    />
                    <div className="icon-container blue" style={{ marginBottom: '1rem' }}>
                        <UploadCloud size={48} />
                    </div>
                    <p className="dropzone-text">{file ? file.name : "Choose a PDF or drag it here"}</p>
                    {loading && <p style={{ fontSize: '0.8rem', marginTop: '1rem', color: 'var(--primary)' }}>Embedding document... {uploadProgress}%</p>}
                </div>

                {error && <div className="error-toast" style={{ marginTop: '1.5rem' }}>{error}</div>}

                <button
                    className="upload-btn primary"
                    onClick={handleUpload}
                    disabled={!file || loading}
                    style={{ width: '100%', marginTop: '1.5rem', padding: '1.1rem', borderRadius: '12px', fontSize: '1rem', fontWeight: '600' }}
                >
                    {loading ? "Generating notebook..." : "Create Notebook"}
                </button>
            </div>
        </div>
    );
};

export default UploadPage;
