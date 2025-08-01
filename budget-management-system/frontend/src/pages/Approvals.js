import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { requestsAPI } from '../services/api';
import Layout from '../components/Layout';

const Approvals = () => {
  const { user } = useAuth();
  const [pendingRequests, setPendingRequests] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [processingId, setProcessingId] = useState(null);
  const [showRejectModal, setShowRejectModal] = useState(false);
  const [rejectingRequest, setRejectingRequest] = useState(null);
  const [rejectionReason, setRejectionReason] = useState('');

  useEffect(() => {
    fetchPendingRequests();
  }, []);

  const fetchPendingRequests = async () => {
    try {
      setLoading(true);
      const response = await requestsAPI.getPendingRequests();
      setPendingRequests(response.data.requests);
    } catch (err) {
      setError('Failed to load pending requests');
      console.error('Pending requests error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async (requestId) => {
    setProcessingId(requestId);
    try {
      await requestsAPI.approveRequest(requestId);
      fetchPendingRequests(); // Refresh the list
    } catch (err) {
      setError('Failed to approve request');
      console.error('Approve error:', err);
    } finally {
      setProcessingId(null);
    }
  };

  const handleRejectClick = (request) => {
    setRejectingRequest(request);
    setShowRejectModal(true);
  };

  const handleRejectSubmit = async (e) => {
    e.preventDefault();
    if (!rejectingRequest) return;

    setProcessingId(rejectingRequest.id);
    try {
      await requestsAPI.rejectRequest(rejectingRequest.id, rejectionReason);
      setShowRejectModal(false);
      setRejectingRequest(null);
      setRejectionReason('');
      fetchPendingRequests(); // Refresh the list
    } catch (err) {
      setError('Failed to reject request');
      console.error('Reject error:', err);
    } finally {
      setProcessingId(null);
    }
  };

  const getStatusBadge = (status) => {
    const statusConfig = {
      pending: { bg: 'bg-yellow-100', text: 'text-yellow-800', label: 'Pending' },
      approved: { bg: 'bg-green-100', text: 'text-green-800', label: 'Approved' },
      rejected: { bg: 'bg-red-100', text: 'text-red-800', label: 'Rejected' }
    };

    const config = statusConfig[status] || statusConfig.pending;
    
    return (
      <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${config.bg} ${config.text}`}>
        {config.label}
      </span>
    );
  };

  const getCurrentLevelText = (request) => {
    const levels = {
      1: 'Awaiting HOD Approval',
      2: 'Awaiting Finance Approval',
      3: 'Awaiting Admin Approval'
    };
    
    return levels[request.current_level] || 'Unknown';
  };

  const getPageTitle = () => {
    switch (user?.role) {
      case 'hod':
        return 'Pending HOD Approvals';
      case 'finance':
        return 'Pending Finance Approvals';
      case 'admin':
        return 'Pending Admin Approvals';
      default:
        return 'Pending Approvals';
    }
  };

  if (loading) {
    return (
      <Layout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-primary-600"></div>
        </div>
      </Layout>
    );
  }

  return (
    <Layout>
      <div className="space-y-6">
        {/* Header */}
        <div className="flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-900">{getPageTitle()}</h1>
          <div className="text-sm text-gray-500">
            {pendingRequests.length} request{pendingRequests.length !== 1 ? 's' : ''} pending
          </div>
        </div>

        {error && (
          <div className="rounded-md bg-red-50 p-4">
            <div className="flex">
              <div className="flex-shrink-0">
                <svg className="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                </svg>
              </div>
              <div className="ml-3">
                <h3 className="text-sm font-medium text-red-800">{error}</h3>
              </div>
            </div>
          </div>
        )}

        {/* Pending Requests List */}
        <div className="bg-white shadow overflow-hidden sm:rounded-md">
          <ul className="divide-y divide-gray-200">
            {pendingRequests.length === 0 ? (
              <li className="px-6 py-4 text-center text-gray-500">
                No pending requests for approval
              </li>
            ) : (
              pendingRequests.map((request) => (
                <li key={request.id} className="px-6 py-4 hover:bg-gray-50">
                  <div className="flex items-center justify-between">
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center justify-between">
                        <h3 className="text-lg font-medium text-gray-900 truncate">
                          {request.title}
                        </h3>
                        <div className="flex items-center space-x-2">
                          {getStatusBadge(request.status)}
                          <span className="text-lg font-semibold text-primary-600">
                            ${request.amount.toLocaleString()}
                          </span>
                        </div>
                      </div>
                      
                      <p className="mt-1 text-sm text-gray-600">
                        {request.description}
                      </p>
                      
                      <div className="mt-2 flex items-center text-sm text-gray-500 space-x-4">
                        <span>Department: {request.department_name}</span>
                        <span>Created by: {request.creator_name}</span>
                        <span>Date: {new Date(request.created_at).toLocaleDateString()}</span>
                      </div>
                      
                      <div className="mt-2">
                        <span className="text-sm font-medium text-gray-700">
                          Status: {getCurrentLevelText(request)}
                        </span>
                      </div>
                      
                      {/* Approval Progress */}
                      <div className="mt-3">
                        <div className="flex items-center space-x-4 text-xs">
                          <div className={`flex items-center ${request.hod_approved ? 'text-green-600' : 'text-gray-400'}`}>
                            <div className={`w-2 h-2 rounded-full mr-1 ${request.hod_approved ? 'bg-green-500' : 'bg-gray-300'}`}></div>
                            HOD
                          </div>
                          <div className={`flex items-center ${request.finance_approved ? 'text-green-600' : 'text-gray-400'}`}>
                            <div className={`w-2 h-2 rounded-full mr-1 ${request.finance_approved ? 'bg-green-500' : 'bg-gray-300'}`}></div>
                            Finance
                          </div>
                          <div className={`flex items-center ${request.admin_approved ? 'text-green-600' : 'text-gray-400'}`}>
                            <div className={`w-2 h-2 rounded-full mr-1 ${request.admin_approved ? 'bg-green-500' : 'bg-gray-300'}`}></div>
                            Admin
                          </div>
                        </div>
                      </div>

                      {/* Action Buttons */}
                      <div className="mt-4 flex space-x-3">
                        <button
                          onClick={() => handleApprove(request.id)}
                          disabled={processingId === request.id}
                          className="inline-flex items-center px-3 py-2 border border-transparent text-sm leading-4 font-medium rounded-md text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                          {processingId === request.id ? (
                            <>
                              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
                              Processing...
                            </>
                          ) : (
                            <>
                              <svg className="-ml-0.5 mr-2 h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                              </svg>
                              Approve
                            </>
                          )}
                        </button>
                        
                        <button
                          onClick={() => handleRejectClick(request)}
                          disabled={processingId === request.id}
                          className="inline-flex items-center px-3 py-2 border border-transparent text-sm leading-4 font-medium rounded-md text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                          <svg className="-ml-0.5 mr-2 h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                          </svg>
                          Reject
                        </button>
                      </div>
                    </div>
                  </div>
                </li>
              ))
            )}
          </ul>
        </div>

        {/* Reject Modal */}
        {showRejectModal && rejectingRequest && (
          <div className="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
            <div className="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
              <div className="mt-3">
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-lg font-medium text-gray-900">Reject Request</h3>
                  <button
                    onClick={() => {
                      setShowRejectModal(false);
                      setRejectingRequest(null);
                      setRejectionReason('');
                    }}
                    className="text-gray-400 hover:text-gray-600"
                  >
                    <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                    </svg>
                  </button>
                </div>
                
                <div className="mb-4">
                  <h4 className="font-medium text-gray-900">{rejectingRequest.title}</h4>
                  <p className="text-sm text-gray-600 mt-1">${rejectingRequest.amount.toLocaleString()}</p>
                </div>
                
                <form onSubmit={handleRejectSubmit} className="space-y-4">
                  <div>
                    <label htmlFor="reason" className="block text-sm font-medium text-gray-700">
                      Reason for rejection
                    </label>
                    <textarea
                      id="reason"
                      rows={3}
                      required
                      className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-primary-500 focus:border-primary-500 sm:text-sm"
                      value={rejectionReason}
                      onChange={(e) => setRejectionReason(e.target.value)}
                      placeholder="Please provide a reason for rejecting this request..."
                    />
                  </div>
                  
                  <div className="flex justify-end space-x-3 pt-4">
                    <button
                      type="button"
                      onClick={() => {
                        setShowRejectModal(false);
                        setRejectingRequest(null);
                        setRejectionReason('');
                      }}
                      className="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
                    >
                      Cancel
                    </button>
                    <button
                      type="submit"
                      disabled={processingId === rejectingRequest.id}
                      className="px-4 py-2 text-sm font-medium text-white bg-red-600 border border-transparent rounded-md hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:opacity-50"
                    >
                      {processingId === rejectingRequest.id ? 'Rejecting...' : 'Reject Request'}
                    </button>
                  </div>
                </form>
              </div>
            </div>
          </div>
        )}
      </div>
    </Layout>
  );
};

export default Approvals;