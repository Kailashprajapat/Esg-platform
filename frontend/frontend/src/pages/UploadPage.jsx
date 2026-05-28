import { useState } from "react";

import api from "../api/axios";


function UploadPage() {

    const [file, setFile] = useState(null);

    const [sourceType, setSourceType] = useState("sap");


    const handleUpload = async () => {

        const formData = new FormData();

        formData.append("file", file);

        formData.append("source_type", sourceType);

        await api.post("upload/", formData);

        alert("Uploaded Successfully");
    };


    return (

        <div>

            <h1>Upload ESG Data</h1>

            <select
                onChange={(e) => setSourceType(e.target.value)}
            >

                <option value="sap">SAP</option>

                <option value="utility">Utility</option>

                <option value="travel">Travel</option>

            </select>

            <input
                type="file"
                onChange={(e) => setFile(e.target.files[0])}
            />

            <button onClick={handleUpload}>

                Upload

            </button>

        </div>
    );
}

export default UploadPage;



