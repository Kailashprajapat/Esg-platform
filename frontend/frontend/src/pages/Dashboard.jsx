import { useEffect, useState } from "react";

import api from "../api/axios";


function Dashboard() {

    const [records, setRecords] = useState([]);


    useEffect(() => {

       fetchRecords();

    }, []);


    const fetchRecords = async () => {

        const response = await api.get("records/");

        setRecords(response.data);
    };


    const approveRecord = async (id) => {

        await api.post(`approve/${id}/`);

        fetchRecords();
    };


    return (

        <div>

            <h1>Review Dashboard</h1>

            <table border="1">

                <thead>

                    <tr>

                        <th>ID</th>

                        <th>Category</th>

                        <th>Status</th>

                        <th>Action</th>

                    </tr>

                </thead>

                <tbody>

                    {records.map((record) => (

                        <tr key={record.id}>

                            <td>{record.id}</td>

                            <td>{record.category}</td>

                            <td>{record.status}</td>

                            <td>

                                <button
                                    onClick={() =>
                                        approveRecord(record.id)
                                    }
                                >
                                    Approve
                                </button>

                            </td>

                        </tr>
                    ))}

                </tbody>

            </table>

        </div>
    );
}

export default Dashboard