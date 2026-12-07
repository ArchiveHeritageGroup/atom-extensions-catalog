declare interface IAtomArchivePushCommandSetStrings {
  Title: string;
  NothingSelected: string;
  NotConfigured: string;
  NotALibrary: string;
  SelectedCount: string;
  Loading: string;
  Submitting: string;
  Repository: string;
  RepositoryFixed: string;
  RepositoryHelp: string;
  Parent: string;
  ParentHelp: string;
  InvalidId: string;
  ReviewItem: string;
  Reviewed: string;
  ApplyToAll: string;
  ComplianceTag: string;
  NoEditableFields: string;
  PushButton: string;
  Cancel: string;
  Close: string;
  CheckAgain: string;
  Retry: string;
  JobQueued: string;
  JobRunning: string;
  JobCompleted: string;
  JobFailed: string;
  JobTimeout: string;
  ReviewAllFirst: string;
}

declare module 'AtomArchivePushCommandSetStrings' {
  const strings: IAtomArchivePushCommandSetStrings;
  export = strings;
}
