// import { useState } from "react";

// function UploadBox({ setDocumentId }) {
//   const [uploading, setUploading] = useState(false);
//   const [error, setError] = useState("");

//   const handleUpload = async (e) => {
//     const file = e.target.files[0];
//     if (!file) return;

//     // Validate file size (max 10MB)
//     if (file.size > 10 * 1024 * 1024) {
//       setError("File size must be less than 10MB");
//       return;
//     }

//     setError("");
//     setUploading(true);

//     const formData = new FormData();
//     formData.append("file", file);

//     try {
//       const res = await fetch("http://127.0.0.1:8000/upload", {
//         method: "POST",
//         body: formData,
//       });

//       if (!res.ok) {
//         throw new Error("Upload failed");
//       }

//       const data = await res.json();
//       setDocumentId(data.document_id);
//     } catch (err) {
//       setError("Upload failed. Please try again.");
//       setUploading(false);
//     }
//   };

//   return (
//     <div className="upload-box">
//       <h1>SIRA</h1>
//       <p>Upload a document and ask questions</p>
      
//       <label className="upload-area">
//         <input
//           type="file"
//           accept=".pdf,.doc,.docx,.txt,.md"
//           onChange={handleUpload}
//           disabled={uploading}
//         />
//         <span>
//           {uploading ? "Uploading..." : "Click to upload Document"}
//         </span>
//       </label>

//       {error && (
//         <div style={{
//           marginTop: "20px",
//           color: "#dc2626",
//           fontSize: "14px",
//           fontWeight: "500",
//           background: "#fee2e2",
//           padding: "12px 16px",
//           borderRadius: 12,
//           animation: "fadeInSlide 0.3s ease"
//         }}>
//           {error}
//         </div>
//       )}

//       <div className="file-info">
//         Supported: files up to 10MB
//       </div>
//     </div>
//   );
// }

// export default UploadBox;
import { useState } from "react";

function UploadBox({ setDocumentId }) {
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");

  const handleUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    if (file.size > 10 * 1024 * 1024) {
      setError("File size must be less than 10MB");
      return;
    }

    setError("");
    setUploading(true);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) throw new Error("Upload failed");

      const data = await res.json();
      setDocumentId(data.document_id);
    } catch (err) {
      setError("Upload failed. Please try again.");
      setUploading(false);
    }
  };

  return (
    <div className="upload-box">
      <h1>SIRA</h1>
      <p>Upload a document and ask questions</p>

      <label className="upload-area">
        {/* hidden input */}
        <input
          type="file"
          accept=".pdf,.doc,.docx,.txt,.md"
          onChange={handleUpload}
          disabled={uploading}
        />

        {/* ICON */}
        <img
          src="https://cdn-icons-png.flaticon.com/512/337/337946.png"
          alt="upload"
          className="upload-icon"
        />

        {/* TEXT */}
        <span>
          {uploading ? "Uploading..." : "Click to upload Document"}
        </span>

        <p className="file-info">
          Supported: files up to 10MB
        </p>
      </label>

      {/* ERROR */}
      {error && (
        <div className="error-box">
          {error}
        </div>
      )}

      {/* FOOTER */}
      <div className="footer">
        Made with ❤️ by <span>Sahil & Sagar</span> <br />
        © 2026 All rights reserved
      </div>
    </div>
  );
}

export default UploadBox;