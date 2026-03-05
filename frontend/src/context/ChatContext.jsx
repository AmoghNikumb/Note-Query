import React, { createContext, useState, useContext } from 'react';

const ChatContext = createContext(null);

export const useChatContext = () => {
    const context = useContext(ChatContext);
    if (!context) {
        throw new Error('useChatContext must be used within a ChatProvider');
    }
    return context;
};

export const ChatProvider = ({ children }) => {
    const [documentId, setDocumentId] = useState(null);
    const [docMetadata, setDocMetadata] = useState(null); // { name, pages }
    const [summary, setSummary] = useState([]); // List of highlights
    const [chatHistory, setChatHistory] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const addMessageToHistory = (message) => {
        setChatHistory((prev) => [...prev, message]);
    };

    const clearChat = () => {
        setChatHistory([]);
        setDocumentId(null);
        setDocMetadata(null);
        setSummary([]);
        setError(null);
    };

    const value = {
        documentId,
        setDocumentId,
        docMetadata,
        setDocMetadata,
        summary,
        setSummary,
        chatHistory,
        addMessageToHistory,
        loading,
        setLoading,
        error,
        setError,
        clearChat,
    };

    return <ChatContext.Provider value={value}>{children}</ChatContext.Provider>;
};
