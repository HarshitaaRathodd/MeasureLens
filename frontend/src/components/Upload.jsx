import { useState } from "react";
import { measureObject } from "../api";

function Upload() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");
  const [preview, setPreview] = useState(null);

  const handleFile = (e) => {
    const f = e.target.files[0];
    setFile(f);
    setPreview(URL.createObjectURL(f));
  };

  const handleUpload = async () => {
    if (!file) return;

    try {
      const res = await measureObject(file);
      setResult(res.result);
    } catch (err) {
      setResult("Error ❌");
    }
  };

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h1>Measure Lens</h1>

      <input type="file" onChange={handleFile} />

      {preview && (
        <div>
          <img src={preview} alt="preview" width="200" />
        </div>
      )}

      <br />

      <button onClick={handleUpload}>Measure</button>

      {result && <p>{result}</p>}
    </div>
  );
}

export default Upload;