import { useState } from "react";

type Props = {
  onClose: () => void;
};

export default function ChatPanel({ onClose }: Props) {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content: "Ask me anything about this requirement or its evidence."
    }
  ]);
  const [input, setInput] = useState("");

  const sendMessage = () => {
    if (!input.trim()) return;

    setMessages((prev) => [
      ...prev,
      { role: "user", content: input },
      { role: "assistant", content: "(AI response placeholder)" }
    ]);

    setInput("");
  };

  return (
    <>
      {/* Backdrop */}
      <div
        onClick={onClose}
        className="fixed inset-0 bg-black/20 z-40"
      />

      {/* Panel */}
      <div className="fixed right-0 top-0 h-full w-[420px] bg-white shadow-2xl z-50 flex flex-col">
        <div className="p-4 border-b flex justify-between items-center">
          <h2 className="font-semibold">AI Chat</h2>
          <button
            onClick={onClose}
            className="text-gray-500 hover:text-black"
          >
            ✕
          </button>
        </div>

        <div className="flex-1 overflow-y-auto p-4 space-y-3">
          {messages.map((msg, idx) => (
            <div
              key={idx}
              className={`p-3 rounded-xl text-sm max-w-[85%] ${
                msg.role === "user"
                  ? "bg-blue-500 text-white ml-auto"
                  : "bg-gray-100 text-gray-800"
              }`}
            >
              {msg.content}
            </div>
          ))}
        </div>

        <div className="p-4 border-t flex gap-2">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && sendMessage()}
            className="flex-1 border rounded-lg px-3 py-2 text-sm"
            placeholder="Ask about missing evidence, assumptions, controls..."
          />
          <button
            onClick={sendMessage}
            className="bg-green-500 text-white px-4 rounded-lg hover:bg-green-600"
          >
            Send
          </button>
        </div>
      </div>
    </>
  );
}
