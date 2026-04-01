import axios from "axios";

export const measureObject = async (file) => {
  const formData = new FormData();
  formData.append("file", file);

  const res = await axios.post(
    "http://127.0.0.1:8000/measure",
    formData
  );

  return res.data;
};