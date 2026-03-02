import { useState } from "react";
import MemberList from "./components/MemberList";
import MemberFormModal from "./components/MemberFormModal";

function App() {
  const [modalOpen, setModalOpen] = useState(false);
  const [editingMember, setEditingMember] = useState(null);
  const [refreshKey, setRefreshKey] = useState(0);

  const handleCreate = () => {
    setEditingMember(null);
    setModalOpen(true);
  };

  const handleEdit = (member) => {
    setEditingMember(member);
    setModalOpen(true);
  };

  const handleModalClose = () => {
    setModalOpen(false);
    setEditingMember(null);
    setRefreshKey((k) => k + 1);
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
          <h1 className="text-2xl font-bold text-gray-900">
            Member Management System
          </h1>
        </div>
      </header>

      <main className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
        <MemberList
          key={refreshKey}
          onAddMember={handleCreate}
          onEditMember={handleEdit}
        />
      </main>

      {modalOpen && (
        <MemberFormModal member={editingMember} onClose={handleModalClose} />
      )}
    </div>
  );
}

export default App;
