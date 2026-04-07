import { useState } from "react";
import UploadBox from "./components/UploadBox";
import Chat from "./components/Chat";
import "./index.css";

function App() {
  const [documentId, setDocumentId] = useState(null);

  return (
    <div className="app">
      {!documentId ? (
        <UploadBox setDocumentId={setDocumentId} />
      ) : (
        <Chat documentId={documentId} />
      )}
    </div>
  );
}

export default App;