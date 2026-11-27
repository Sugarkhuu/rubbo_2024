function S = sparse(varargin)
% Compatibility shim: Dynare 7 generates sparse(i,j,v,m,n) calls with int32 index vectors, which
% MATLAB < R2020a rejects. Convert integer arguments to double and call the builtin. Numerically identical.
% Only needed on machines with MATLAB R2018a + Dynare 7 (add this folder to the path AFTER Dynare).
for k = 1:numel(varargin)
    if isinteger(varargin{k})
        varargin{k} = double(varargin{k});
    end
end
S = builtin('sparse', varargin{:});
end
