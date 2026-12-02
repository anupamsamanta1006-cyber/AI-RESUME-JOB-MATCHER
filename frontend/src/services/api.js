

import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const matchResumePDF = async (file, jobDescription) => {
  const formData = new FormData();

  formData.append("file", file);
  formData.append("job_description", jobDescription);

  const response = await API.post(
    "/match-resume-pdf",
    formData
  );

  return response.data;
};
