import { useState, useRef, useEffect } from "react";
import ReactMarkdown from "react-markdown";

function Chat({ documentId }) {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const messagesEndRef = useRef(null);
  const textareaRef = useRef(null);

  /* ================= SCROLL ================= */
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: messages.length > 1 ? "smooth" : "auto",
    });
  }, [messages, loading]);

  /* ================= AUTO RESIZE ================= */
  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = "auto";
      textareaRef.current.style.height =
        Math.min(textareaRef.current.scrollHeight, 120) + "px";
    }
  }, [question]);

  /* ================= ASK ================= */
  const ask = async () => {
    if (!question.trim() || loading) return;

    const currentQuestion = question;

    setQuestion("");
    textareaRef.current?.focus();

    // user message
    setMessages((prev) => [
      ...prev,
      { type: "user", text: currentQuestion },
    ]);

    setTimeout(() => setLoading(true), 120);

    try {
      const res = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          document_id: documentId,
          question: currentQuestion,
        }),
      });

      const data = await res.json();

      setTimeout(() => {
        setMessages((prev) => [
          ...prev,
          { type: "bot", text: data.answer },
        ]);
        setLoading(false);
      }, 400);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          type: "bot",
          text: "Sorry, something went wrong. Try again.",
        },
      ]);
      setLoading(false);
    }
  };

  /* ================= ENTER ================= */
  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      ask();
    }
  };

  return (
    <div className="chat">
      {/* HEADER */}
      <div className="chat-header">
        <div className="header-content">
          <h2>SIRA</h2>
          <p className="subtitle">
            Semantic Information Retrieval Assistant
          </p>
        </div>
      </div>

      {/* MESSAGES */}
      <div className="messages">
        {messages.length === 0 && (
          <div className="empty-state">
            <div className="emoji">💬</div>
            <p className="title">Start a conversation</p>
            <p className="desc">Ask anything about your document</p>
          </div>
        )}

        {messages.map((m, i) => (
          <div key={i} className="message-wrapper">
            {m.type === "user" ? (
              <div className="user-msg bubble q">{m.text}</div>
            ) : (
              <div className="bot-msg bubble a">
                <ReactMarkdown
                  components={{
                    p: ({ children }) => (
                      <p style={{ margin: "4px 0" }}>{children}</p>
                    ),
                    ul: ({ children }) => (
                      <ul style={{ margin: "4px 0", paddingLeft: "16px" }}>
                        {children}
                      </ul>
                    ),
                    li: ({ children }) => (
                      <li style={{ margin: "3px 0" }}>{children}</li>
                    ),
                    strong: ({ children }) => (
                      <strong
                        style={{
                          display: "block",
                          margin: "6px 0 2px",
                          fontWeight: 600,
                        }}
                      >
                        {children}
                      </strong>
                    ),
                  }}
                >
                  {m.text
                    .replace(/\n{2,}/g, "\n")
                    .replace(
                      /(Definition:|Key Points:|Example:|Summary:)\n/g,
                      "$1 "
                    )
                    .replace(/\n- /g, "\n- ")
                    .replace(
                      /(Definition:|Key Points:|Example:|Summary:)/g,
                      "**$1**"
                    )}
                </ReactMarkdown>
              </div>
            )}
          </div>
        ))}

        {/* Typing */}
        {loading && (
          <div className="message-wrapper">
            <div className="bot-msg bubble a typing">
              <span></span>
              <span></span>
              <span></span>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* INPUT */}
      <div className="input-box">
        <div className="input-container">
          <textarea
            ref={textareaRef}
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask a question..."
            rows={1}
            disabled={loading}
          />

          <button onClick={ask} disabled={loading || !question.trim()}>
            →
          </button>
        </div>
      </div>
    </div>
  );
}

export default Chat;