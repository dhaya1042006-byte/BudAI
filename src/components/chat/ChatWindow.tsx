import ReactMarkdown from "react-markdown";
import { Prism as SyntaxHighlighter } from "react-syntax-highlighter";
import { vscDarkPlus } from "react-syntax-highlighter/dist/esm/styles/prism";
import { useState } from "react";

type Message = {
  text: string;
  sender: "user" | "ai";
};

type ChatWindowProps = {
  messages: Message[];
};

function CodeBlock({
  language,
  code,
}: {
  language: string;
  code: string;
}) {
  const [copied, setCopied] = useState(false);

  const handleCopy = async () => {
    await navigator.clipboard.writeText(code);
    setCopied(true);

    setTimeout(() => {
      setCopied(false);
    }, 1500);
  };

  return (
    <div className="code-container">

      <div className="code-header">
        <span>{language || "code"}</span>

        <button onClick={handleCopy}>
          {copied ? "Copied ✓" : "Copy"}
        </button>
      </div>

      <SyntaxHighlighter
        language={language || "text"}
        style={vscDarkPlus}
        customStyle={{
          margin: 0,
          padding: "16px",
          background: "transparent",
          fontSize: "14px",
          lineHeight: "1.6",
        }}
      >
        {code}
      </SyntaxHighlighter>

    </div>
  );
}

function ChatWindow({ messages }: ChatWindowProps) {
  return (
    <div className="chat-window">

      {messages.length === 0 ? (
        <div className="welcome">
          <h2>Welcome to BudAI</h2>
          <p>Your personal AI assistant</p>
        </div>
      ) : (

        messages.map((message, index) => (

          <div
            key={index}
            className={`message ${message.sender}`}
          >

            <strong>
              {message.sender === "user" ? "You" : "BudAI"}
            </strong>

            <div className="message-content">

              <ReactMarkdown
                components={{
                  code({ className, children, ...props }) {

                    const match = /language-(\w+)/.exec(
                      className || ""
                    );

                    const code = String(children).replace(
                      /\n$/,
                      ""
                    );

                    // Inline code
                    if (!match) {
                      return (
                        <code
                          className="inline-code"
                          {...props}
                        >
                          {children}
                        </code>
                      );
                    }

                    // Code block
                    return (
                      <CodeBlock
                        language={match[1]}
                        code={code}
                      />
                    );
                  },
                }}
              >
                {message.text}
              </ReactMarkdown>

            </div>

          </div>

        ))
      )}

    </div>
  );
}

export default ChatWindow;