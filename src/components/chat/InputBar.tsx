import { useState } from "react";

type InputBarProps = {
  onSend: (text: string) => void;
};

function InputBar({ onSend }: InputBarProps) {
  const [text, setText] = useState("");

  const handleSubmit = () => {
    const message = text.trim();

    if (!message) return;

    onSend(message);
    setText("");
  };

  const handleKeyDown = (
    e: React.KeyboardEvent<HTMLInputElement>
  ) => {
    if (e.key === "Enter") {
      e.preventDefault();
      handleSubmit();
    }
  };

  return (
    <div className="input-bar">

      <input
        type="text"
        placeholder="Message BUD..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        onKeyDown={handleKeyDown}
        autoComplete="off"
      />

      <button
        type="button"
        onClick={handleSubmit}
        disabled={!text.trim()}
      >
        ➜
      </button>

    </div>
  );
}

export default InputBar;