from abc import ABC, abstractmethod


class IDatabase(ABC):

    # Connect
    @abstractmethod
    def connect(self, *args, **kwargs):
        raise NotImplementedError()
    
    @abstractmethod
    def disconnect(self, *args, **kwargs):
        raise NotImplementedError()

    # Create
    @abstractmethod
    def create_table(self, *args, **kwargs):
        raise NotImplementedError()
    
    @abstractmethod
    def create_row(self, *args, **kwargs):
        raise NotImplementedError()
    
    @abstractmethod
    def create_rows(self, *args, **kwargs):
        raise NotImplementedError()
    
    # # Read
    @abstractmethod
    def list_tables(self, *args, **kwargs):
        raise NotImplementedError()

    @abstractmethod
    def read_row(self, *args, **kwargs):
        raise NotImplementedError()
    
    # @abstractmethod
    # def read_rows(self, *args, **kwargs):
    #     raise NotImplementedError()
    
    # # Update
    # @abstractmethod
    # def update_row(self, *args, **kwargs):
    #     raise NotImplementedError()
    
    # @abstractmethod
    # def update_rows(self, *args, **kwargs):
    #     raise NotImplementedError()

    # # Delete
    # @abstractmethod
    # def delete_row(self, *args, **kwargs):
    #     raise NotImplementedError()
    
    # @abstractmethod
    # def delete_rows(self, *args, **kwargs):
    #     raise NotImplementedError()
